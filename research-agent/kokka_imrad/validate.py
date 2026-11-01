"""Deterministic checks for the imrad vertical.

These are the task-native verifiers that Argus consults before a stage can
close (``stages.stage_completion_issues``). They never judge scientific
quality; that belongs to the independent Reviewer. They catch what can be
checked mechanically: structure, traceability between sections, citations,
placeholders, and fabricated results in a plan that has not run yet.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterator

BRIEF_PATH = Path("research") / "BRIEF.md"
LAYOUT_PATH = Path("research") / "IMRAD_LAYOUT.json"
LAYOUT_MD_PATH = Path("research") / "IMRAD_LAYOUT.md"
REVIEW_PATH = Path("research") / "REVIEW.md"

BRIEF_SECTIONS = (
    "Topic",
    "Goal",
    "Primary research question",
    "Audience",
    "Constraints",
    "Prior work",
)
MIN_PRIOR_WORK_SOURCES = 3

_PLACEHOLDER = re.compile(
    r"\b(TBD|TBC|TODO|FIXME|XXX)\b|lorem ipsum|\[\s*(?:\.\.\.|…|insert[^\]]*|placeholder[^\]]*)\s*\]|<\s*insert",
    re.IGNORECASE,
)
# Phrases that report findings. A layout is written before any data is
# analysed, so these can only be invented results.
_FINDING = re.compile(
    r"\b(we found|we observed|results (?:show|showed|indicate|indicated|demonstrate|demonstrated)"
    r"|(?:was|were) (?:statistically )?significant|the data (?:show|showed))\b"
    r"|\bp\s*=\s*0?\.\d+",
    re.IGNORECASE,
)
_LINK = re.compile(r"https?://\S+|\bdoi:\s*10\.\d{4,9}/\S+|\b10\.\d{4,9}/\S+", re.IGNORECASE)


@lru_cache(maxsize=1)
def _schema() -> dict[str, Any]:
    return json.loads((Path(__file__).parent / "layout_schema.json").read_text(encoding="utf-8"))


def _strings(value: Any, path: str = "") -> Iterator[tuple[str, str]]:
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from _strings(item, f"{path}.{key}" if path else key)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from _strings(item, f"{path}[{index}]")


def placeholder_issues(text: str, where: str) -> list[str]:
    match = _PLACEHOLDER.search(text)
    return [f"{where}: placeholder text {match.group(0)!r}"] if match else []


def validate_layout(data: Any) -> list[str]:
    """Return every mechanical problem with an IMRaD layout (empty means it passes)."""
    import jsonschema

    validator = jsonschema.Draft202012Validator(_schema())
    schema_errors = sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path))
    if schema_errors:
        return [
            f"schema: {'/'.join(str(p) for p in err.absolute_path) or '<root>'}: {err.message}"
            for err in schema_errors
        ]

    issues: list[str] = []

    def duplicates(items: list[dict[str, Any]], label: str) -> set[str]:
        ids = [item["id"] for item in items]
        for dup in sorted({i for i in ids if ids.count(i) > 1}):
            issues.append(f"{label}: duplicate id {dup}")
        return set(ids)

    rq_ids = duplicates(data["research_questions"], "research_questions")
    routes = data["methods"]["routes"]
    route_ids = duplicates(routes, "methods.routes")
    live_routes = {r["id"] for r in routes if r["status"] != "rejected"}
    result_ids = duplicates(data["results_plan"], "results_plan")
    source_ids = duplicates(data["references"], "references")
    del result_ids

    def unknown(refs: list[str], known: set[str], where: str, label: str) -> None:
        for ref in refs:
            if ref not in known:
                issues.append(f"{where}: unknown {label} {ref}")

    # Citations: every Introduction claim cites a listed source with a locator.
    intro = data["introduction"]
    for i, claim in enumerate(intro["background"]):
        unknown(claim["sources"], source_ids, f"introduction.background[{i}]", "source")
    unknown(intro["gap"]["sources"], source_ids, "introduction.gap", "source")
    for ref in data["references"]:
        if not (ref.get("url") or ref.get("doi")):
            issues.append(f"references.{ref['id']}: needs a url or doi so it can be checked")
    cited = {s for c in intro["background"] for s in c["sources"]} | set(intro["gap"]["sources"])
    for sid in sorted(source_ids - cited):
        issues.append(f"references.{sid}: listed but never cited in the Introduction")

    # Methods: routes are revisable bets, each with a reason and an alternative.
    for route in routes:
        where = f"methods.routes.{route['id']}"
        unknown(route["rqs"], rq_ids, where, "research question")
        if route["status"] == "rejected" and not route.get("rejection_reason", "").strip():
            issues.append(f"{where}: a rejected route must record rejection_reason")
    for i, threat in enumerate(data["methods"]["threats_to_validity"]):
        unknown(threat["routes"], route_ids, f"methods.threats_to_validity[{i}]", "route")
    threatened = {r for t in data["methods"]["threats_to_validity"] for r in t["routes"]}
    for rid in sorted(live_routes - threatened):
        issues.append(f"methods.routes.{rid}: no threat to validity is recorded for this route")

    # Results plan and Discussion reference real questions and live routes.
    for item in data["results_plan"]:
        where = f"results_plan.{item['id']}"
        unknown(item["rqs"], rq_ids, where, "research question")
        unknown(item["routes"], route_ids, where, "route")
        for rid in item["routes"]:
            if rid in route_ids and rid not in live_routes:
                issues.append(f"{where}: depends on rejected route {rid}")
    for i, interp in enumerate(data["discussion"]["interpretations"]):
        unknown(interp["rqs"], rq_ids, f"discussion.interpretations[{i}]", "research question")

    # Traceability: every question is answered end to end.
    for rq in sorted(rq_ids):
        if not any(rq in r["rqs"] for r in routes if r["status"] != "rejected"):
            issues.append(f"traceability: {rq} has no live method route")
        if not any(rq in r["rqs"] for r in data["results_plan"]):
            issues.append(f"traceability: {rq} has no planned result")
        if not any(rq in d["rqs"] for d in data["discussion"]["interpretations"]):
            issues.append(f"traceability: {rq} has no interpretation in the Discussion")

    # Text quality: no placeholders anywhere, no invented findings in the plan.
    for where, text in _strings(data):
        issues.extend(placeholder_issues(text, where))
    for section in ("results_plan", "discussion"):
        for where, text in _strings(data[section], section):
            if where.endswith(".decision_rule"):
                continue  # thresholds such as "p < 0.05" are legitimate rules
            match = _FINDING.search(text)
            if match:
                issues.append(
                    f"{where}: reads like a finding ({match.group(0)!r}); a layout plans results, it does not report them"
                )
    return issues


def _sections(markdown: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    current = None
    for line in markdown.splitlines():
        heading = re.match(r"^##\s+(.+?)\s*$", line)
        if heading:
            current = heading.group(1).strip()
            sections[current] = ""
        elif current is not None:
            sections[current] += line + "\n"
    return sections


def validate_brief(project_root: Path) -> list[str]:
    path = project_root / BRIEF_PATH
    if not path.is_file():
        return [f"{BRIEF_PATH}: missing"]
    text = path.read_text(encoding="utf-8")
    sections = _sections(text)
    issues: list[str] = []
    for name in BRIEF_SECTIONS:
        body = sections.get(name, "").strip()
        if not body:
            issues.append(f"{BRIEF_PATH}: section '## {name}' is missing or empty")
    links = _LINK.findall(sections.get("Prior work", ""))
    if len(set(links)) < MIN_PRIOR_WORK_SOURCES:
        issues.append(
            f"{BRIEF_PATH}: Prior work lists {len(set(links))} checkable sources (url or doi); "
            f"at least {MIN_PRIOR_WORK_SOURCES} are required"
        )
    issues.extend(placeholder_issues(text, str(BRIEF_PATH)))
    return issues


def load_layout(project_root: Path) -> tuple[Any, list[str]]:
    path = project_root / LAYOUT_PATH
    if not path.is_file():
        return None, [f"{LAYOUT_PATH}: missing"]
    try:
        return json.loads(path.read_text(encoding="utf-8")), []
    except json.JSONDecodeError as exc:
        return None, [f"{LAYOUT_PATH}: invalid JSON ({exc})"]


def validate_layout_files(project_root: Path) -> list[str]:
    from .render import render_markdown

    data, issues = load_layout(project_root)
    if issues:
        return issues
    issues = [f"{LAYOUT_PATH}: {msg}" for msg in validate_layout(data)]
    if issues:
        return issues
    md_path = project_root / LAYOUT_MD_PATH
    if not md_path.is_file():
        return [f"{LAYOUT_MD_PATH}: missing; run `kokka-research render`"]
    if md_path.read_text(encoding="utf-8") != render_markdown(data):
        return [f"{LAYOUT_MD_PATH}: out of date with {LAYOUT_PATH}; run `kokka-research render`"]
    return []


def validate_review(project_root: Path) -> list[str]:
    from .publish_check import scan_tree

    path = project_root / REVIEW_PATH
    if not path.is_file():
        return [f"{REVIEW_PATH}: missing"]
    text = path.read_text(encoding="utf-8")
    issues: list[str] = []
    verdict = re.search(r"^\*{0,2}Verdict:?\*{0,2}:?\s*(\w+)", text, re.IGNORECASE | re.MULTILINE)
    if not verdict:
        issues.append(f"{REVIEW_PATH}: needs a 'Verdict: accept' or 'Verdict: revise' line")
    elif verdict.group(1).lower() != "accept":
        issues.append(f"{REVIEW_PATH}: verdict is {verdict.group(1)!r}, not accept")
    issues.extend(placeholder_issues(text, str(REVIEW_PATH)))
    issues.extend(validate_layout_files(project_root))
    issues.extend(f"public-ready: {f}" for f in scan_tree(project_root / "research"))
    return issues
