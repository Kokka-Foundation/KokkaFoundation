"""Render IMRAD_LAYOUT.json as readable Markdown (IMRAD_LAYOUT.md).

The JSON is the source of truth; the Markdown is regenerated from it and the
validator rejects a stale copy, so the two can never disagree.
"""
from __future__ import annotations

from typing import Any


def _list(items: list[str]) -> list[str]:
    return [f"- {item}" for item in items]


def _cites(ids: list[str]) -> str:
    return " " + "".join(f"[{i}]" for i in ids) if ids else ""


def render_markdown(data: dict[str, Any]) -> str:
    out: list[str] = [f"# {data['title']}", ""]
    out += [f"**Topic:** {data['topic']}", "", f"**Goal:** {data['goal']}", ""]
    out += ["_This is a research layout: a plan for the study. The Results section describes what will be produced, not findings._", ""]

    out += ["## Research questions", ""]
    for rq in data["research_questions"]:
        kind = f" _({rq['kind']})_" if rq.get("kind") else ""
        out.append(f"- **{rq['id']}**{kind}: {rq['question']}")
        if rq.get("hypothesis"):
            out.append(f"  - Hypothesis: {rq['hypothesis']}")
    out.append("")

    intro = data["introduction"]
    out += ["## Introduction", "", "### Background", ""]
    out += [f"- {c['statement']}{_cites(c['sources'])}" for c in intro["background"]]
    out += ["", "### Gap", "", f"{intro['gap']['statement']}{_cites(intro['gap']['sources'])}", ""]
    out += ["### Significance", "", intro["significance"], ""]

    methods = data["methods"]
    out += ["## Methods", "", "### Design", "", methods["design"], ""]
    for route in methods["routes"]:
        label = {"proposed": "proposed", "accepted": "accepted", "rejected": "rejected"}[route["status"]]
        out += [f"### {route['id']}: {route['approach']} ({label})", ""]
        out.append(f"- **Answers:** {', '.join(route['rqs'])}")
        sources = "; ".join(
            f"{d['name']} ({'public' if d['public'] else 'restricted'}; {d['access']})" for d in route["data_sources"]
        )
        out.append(f"- **Data:** {sources}")
        out.append(f"- **Sampling:** {route['sampling']}")
        out.append(f"- **Analysis:** {route['analysis']}")
        out.append(f"- **Why this route:** {route['rationale']}")
        out.append(f"- **Alternatives considered:** {'; '.join(route['alternatives'])}")
        if route["status"] == "rejected":
            out.append(f"- **Rejected because:** {route.get('rejection_reason', '')}")
        out.append("")
    out += ["### Ethics", "", methods["ethics"], ""]
    out += ["### Threats to validity", "", "| Threat | Mitigation | Routes |", "|---|---|---|"]
    out += [f"| {t['threat']} | {t['mitigation']} | {', '.join(t['routes'])} |" for t in methods["threats_to_validity"]]
    out.append("")

    out += ["## Results (planned)", "", "| ID | Output | Answers | From | What it will show | Decision rule |", "|---|---|---|---|---|---|"]
    out += [
        f"| {r['id']} | {r['output']} | {', '.join(r['rqs'])} | {', '.join(r['routes'])} | {r['description']} | {r['decision_rule']} |"
        for r in data["results_plan"]
    ]
    out.append("")

    disc = data["discussion"]
    out += ["## Discussion", "", "### Interpreting each outcome", ""]
    out += [f"- **{', '.join(d['rqs'])}:** if {d['if']}, then {d['then']}" for d in disc["interpretations"]]
    out += ["", "### Limitations", ""] + _list(disc["limitations"])
    out += ["", "### Implications", ""] + _list(disc["implications"])
    out.append("")

    out += ["## References", ""]
    for ref in data["references"]:
        locator = ref.get("doi") and f"https://doi.org/{ref['doi'].removeprefix('https://doi.org/')}" or ref.get("url", "")
        out.append(f"- [{ref['id']}] {ref['citation']} {locator}".rstrip())
    out.append("")
    return "\n".join(out)
