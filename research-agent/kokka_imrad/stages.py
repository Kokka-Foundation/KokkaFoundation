"""Argus vertical ``imrad``: turn a topic and context into a reviewed IMRaD research layout.

Stages run ``scope -> layout -> review``. Each stage closes only when the
deterministic checks in :mod:`kokka_imrad.validate` pass and, because
``REQUIRE_INDEPENDENT_REVIEW`` is set, an independent Reviewer accepts the
work. The Reviewer may roll ``review`` back to ``layout``.

Method choices are recorded in the layout as revisable *routes*, not in the
goal contract. The Argus paper (arXiv 2608.05144, section 7.5) shows what
goes wrong when a planner's early technical bet is frozen into the mission:
later, better-informed roles cannot overturn it. Here only the topic, goal,
question and constraints are binding; any route can be rejected on evidence.
"""
from __future__ import annotations

from pathlib import Path

from argus.skills.stage_machine import ChecklistItem

from . import validate

ARGUS_VERTICAL_API_VERSION = 1
VERTICAL_PURPOSE = (
    "Kokka Foundation IMRaD research layout: from a topic, goal and context, produce a "
    "reviewed, source-backed research plan laid out as Introduction, Methods, Results "
    "and Discussion, ready to execute. Any field. Output is public."
)
VERTICAL_SKILLS = Path(__file__).parent / "skills"

STAGE_ORDER = ("scope", "layout", "review")
CHECKLIST_STAGE_ORDER = STAGE_ORDER
WORKFLOW_MODE = "proportional"
REQUIRE_INDEPENDENT_REVIEW = True
ALLOW_STAGE_ROLLBACK = True
completion_gate = "none"
COMPLETION_CONTRACT_VERSION = 1

VERIFICATION_STAGE_PROFILES = {
    "scope": "explore",
    "layout": "develop",
    "review": "certify",
}
# The Engineer needs the live literature to scope and to cite; the Reviewer
# always runs with live search and owns source checks in ``review``.
ENGINEER_LIVE_SEARCH_STAGES = frozenset({"scope", "layout"})
STAGE_PRIMARY_DELIVERABLES = {
    "scope": (str(validate.BRIEF_PATH),),
    "layout": (str(validate.LAYOUT_PATH), str(validate.LAYOUT_MD_PATH)),
    "review": (str(validate.REVIEW_PATH),),
}


def _checklist(*items: tuple[str, str, str]) -> tuple[ChecklistItem, ...]:
    return tuple(ChecklistItem(*item) for item in items)


CHECKLIST_ITEMS: dict[str, tuple[ChecklistItem, ...]] = {
    "scope": _checklist(
        ("scope.question", "One primary research question is stated, answerable within the constraints.",
         "BRIEF.md '## Primary research question'"),
        ("scope.audience", "The audience and the decision or use the research serves are named.",
         "BRIEF.md '## Audience'"),
        ("scope.constraints", "Time, data access, budget and ethical constraints are recorded.",
         "BRIEF.md '## Constraints'"),
        ("scope.prior_work", "At least three checkable sources establish what is already known.",
         "BRIEF.md '## Prior work' with url or doi per source"),
    ),
    "layout": _checklist(
        ("layout.introduction", "Background, gap and significance are written; every claim cites a listed source.",
         "IMRAD_LAYOUT.json introduction + references"),
        ("layout.methods", "Each research question has a method route with data, sampling, analysis, rationale, "
         "alternatives, ethics and threats to validity.", "IMRAD_LAYOUT.json methods"),
        ("layout.results", "Each research question has planned outputs (table, figure, ...) with a decision rule. "
         "No numbers or findings are invented.", "IMRAD_LAYOUT.json results_plan"),
        ("layout.discussion", "Each research question has an interpretation for the possible outcomes, plus "
         "limitations and implications.", "IMRAD_LAYOUT.json discussion"),
        ("layout.traceability", "The deterministic validator passes and IMRAD_LAYOUT.md is rendered from the JSON.",
         "`kokka-research check` output"),
    ),
    "review": _checklist(
        ("review.scientific", "An independent reviewer judged the questions, design and analysis sound.",
         "REVIEW.md scientific section"),
        ("review.feasibility", "The plan can be carried out with the stated data, time and access.",
         "REVIEW.md feasibility section"),
        ("review.citations", "The reviewer opened the cited sources and they support the claims made.",
         "REVIEW.md citations section"),
        ("review.public_ready", "The project files contain no secrets, personal data or local paths.",
         "`kokka-research check` publish scan"),
        ("review.terminal", "REVIEW.md records 'Verdict: accept'.", "REVIEW.md verdict line"),
    ),
}
PROTECTED_ITEM_IDS = frozenset({"layout.traceability", "review.public_ready", "review.terminal"})


def stage_completion_issues(stage: str, project_root: Path) -> tuple[str, ...]:
    """Argus hook: the blocking issues for closing ``stage`` (empty means it may close)."""
    root = Path(project_root)
    name = (stage or "").strip().lower()
    if name == "scope":
        return tuple(validate.validate_brief(root))
    if name == "layout":
        return tuple(validate.validate_brief(root) + validate.validate_layout_files(root))
    if name == "review":
        return tuple(validate.validate_review(root))
    return (f"unknown imrad stage {name!r}",)


_ROLE_SKILLS = {
    "manager": "manager/imrad-manager.md",
    "planner": "planner/imrad-planning.md",
    "engineer": "engineer/imrad-execution.md",
    "reviewer": "reviewer/imrad-review.md",
}


def role_banner(role: str) -> str:
    """Argus hook: the IMRaD guidance each role receives."""
    skill = _ROLE_SKILLS.get((role or "").strip().lower())
    if skill is None:
        return ""
    text = (VERTICAL_SKILLS / skill).read_text(encoding="utf-8")
    if text.startswith("---"):
        text = text[3:].partition("---")[2]
    return text.strip()


__all__ = [
    "ALLOW_STAGE_ROLLBACK",
    "ARGUS_VERTICAL_API_VERSION",
    "CHECKLIST_ITEMS",
    "CHECKLIST_STAGE_ORDER",
    "COMPLETION_CONTRACT_VERSION",
    "ENGINEER_LIVE_SEARCH_STAGES",
    "PROTECTED_ITEM_IDS",
    "REQUIRE_INDEPENDENT_REVIEW",
    "STAGE_ORDER",
    "STAGE_PRIMARY_DELIVERABLES",
    "VERIFICATION_STAGE_PROFILES",
    "VERTICAL_PURPOSE",
    "VERTICAL_SKILLS",
    "WORKFLOW_MODE",
    "completion_gate",
    "role_banner",
    "stage_completion_issues",
]
