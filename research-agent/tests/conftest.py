from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

GOOD_LAYOUT = {
    "title": "Does a plain-language redesign shorten benefit application times?",
    "topic": "Plain-language redesign of public benefit application forms",
    "goal": "Inform whether agencies should invest in plain-language form redesign.",
    "research_questions": [
        {"id": "RQ1", "question": "Does a plain-language form reduce median completion time?",
         "hypothesis": "Completion time falls after the redesign.", "kind": "comparative"},
    ],
    "introduction": {
        "background": [
            {"statement": "Administrative burden reduces take-up of public benefits.", "sources": ["S1"]},
        ],
        "gap": {"statement": "Few studies measure completion time directly at the form level.", "sources": ["S2"]},
        "significance": "Agencies need evidence before funding redesign work.",
    },
    "methods": {
        "design": "Interrupted time series around the redesign launch date.",
        "routes": [
            {"id": "M1", "rqs": ["RQ1"], "approach": "Interrupted time series on form telemetry",
             "data_sources": [{"name": "Agency form telemetry", "access": "data sharing agreement", "public": False}],
             "sampling": "All submissions 12 months before and after launch",
             "analysis": "Segmented regression on weekly median completion time",
             "rationale": "Uses existing data and controls for pre-existing trends",
             "alternatives": ["Randomised A/B test of the two forms"],
             "status": "proposed"},
        ],
        "ethics": "Only aggregate, de-identified telemetry is analysed under the agency agreement.",
        "threats_to_validity": [
            {"threat": "Concurrent policy changes", "mitigation": "Record and model known policy dates",
             "routes": ["M1"]},
        ],
    },
    "results_plan": [
        {"id": "R1", "rqs": ["RQ1"], "routes": ["M1"], "output": "figure",
         "description": "Weekly median completion time with the fitted segments either side of launch.",
         "decision_rule": "A level drop with 95% CI excluding zero counts as a reduction."},
    ],
    "discussion": {
        "interpretations": [
            {"rqs": ["RQ1"], "if": "completion time drops after launch",
             "then": "plain language likely lowers burden for this form"},
        ],
        "limitations": ["A single agency limits generalisability."],
        "implications": ["Agencies could pilot redesigns on their highest-volume forms."],
    },
    "references": [
        {"id": "S1", "citation": "Herd, P. and Moynihan, D. Administrative Burden. 2018.",
         "url": "https://www.russellsage.org/publications/administrative-burden-1"},
        {"id": "S2", "citation": "Example Journal article on form completion time, 2021.",
         "doi": "10.1000/example.2021.1"},
    ],
}

GOOD_BRIEF = """# Brief

## Topic
Plain-language redesign of public benefit application forms.

## Goal
Inform whether agencies should invest in plain-language redesign.

## Primary research question
Does a plain-language form reduce median completion time?

## Audience
State benefits agency leadership deciding on redesign budgets.

## Constraints
Six months; aggregate telemetry only; no contact with applicants.

## Prior work
- Herd and Moynihan, Administrative Burden: https://www.russellsage.org/publications/administrative-burden-1
- Example form study: https://doi.org/10.1000/example.2021.1
- Plain language guidelines: https://www.plainlanguage.gov/guidelines/
"""


@pytest.fixture
def layout() -> dict:
    return copy.deepcopy(GOOD_LAYOUT)


@pytest.fixture
def project(tmp_path: Path) -> Path:
    from kokka_imrad.render import render_markdown

    research = tmp_path / "research"
    research.mkdir()
    (research / "BRIEF.md").write_text(GOOD_BRIEF, encoding="utf-8")
    (research / "IMRAD_LAYOUT.json").write_text(json.dumps(GOOD_LAYOUT, indent=2), encoding="utf-8")
    (research / "IMRAD_LAYOUT.md").write_text(render_markdown(GOOD_LAYOUT), encoding="utf-8")
    return tmp_path
