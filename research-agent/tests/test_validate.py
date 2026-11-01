from __future__ import annotations

import json

from kokka_imrad import validate


def test_good_layout_passes(layout):
    assert validate.validate_layout(layout) == []


def test_schema_error_reported(layout):
    del layout["methods"]["ethics"]
    issues = validate.validate_layout(layout)
    assert issues and issues[0].startswith("schema:")


def test_rq_without_method_is_flagged(layout):
    layout["research_questions"].append({"id": "RQ2", "question": "Does the redesign change error rates?"})
    issues = validate.validate_layout(layout)
    assert "traceability: RQ2 has no live method route" in issues
    assert "traceability: RQ2 has no planned result" in issues
    assert "traceability: RQ2 has no interpretation in the Discussion" in issues


def test_rejected_route_does_not_count(layout):
    layout["methods"]["routes"][0]["status"] = "rejected"
    layout["methods"]["routes"][0]["rejection_reason"] = "Telemetry is not available."
    issues = validate.validate_layout(layout)
    assert "traceability: RQ1 has no live method route" in issues
    assert any("depends on rejected route M1" in i for i in issues)


def test_rejected_route_needs_reason(layout):
    layout["methods"]["routes"][0]["status"] = "rejected"
    assert any("must record rejection_reason" in i for i in validate.validate_layout(layout))


def test_uncited_claim_source_is_flagged(layout):
    layout["introduction"]["background"][0]["sources"] = ["S9"]
    issues = validate.validate_layout(layout)
    assert "introduction.background[0]: unknown source S9" in issues
    assert "references.S1: listed but never cited in the Introduction" in issues


def test_reference_needs_locator(layout):
    del layout["references"][0]["url"]
    assert "references.S1: needs a url or doi so it can be checked" in validate.validate_layout(layout)


def test_route_without_threat_is_flagged(layout):
    layout["methods"]["threats_to_validity"][0]["routes"] = ["M7"]
    issues = validate.validate_layout(layout)
    assert any("unknown route M7" in i for i in issues)
    assert "methods.routes.M1: no threat to validity is recorded for this route" in issues


def test_placeholder_is_flagged(layout):
    layout["introduction"]["significance"] = "TBD once we talk to the agency."
    assert any("placeholder" in i for i in validate.validate_layout(layout))


def test_fabricated_finding_is_flagged(layout):
    layout["results_plan"][0]["description"] = "We found completion time fell by 30% (p = 0.01)."
    assert any("reads like a finding" in i for i in validate.validate_layout(layout))


def test_decision_rule_threshold_is_allowed(layout):
    layout["results_plan"][0]["decision_rule"] = "Treat p < 0.05 on the level change as a reduction."
    assert validate.validate_layout(layout) == []


def test_project_files_pass(project):
    assert validate.validate_brief(project) == []
    assert validate.validate_layout_files(project) == []


def test_brief_needs_three_sources(project):
    path = project / validate.BRIEF_PATH
    text = path.read_text().replace("- Plain language guidelines: https://www.plainlanguage.gov/guidelines/\n", "")
    path.write_text(text)
    assert any("at least 3 are required" in i for i in validate.validate_brief(project))


def test_stale_markdown_is_flagged(project, layout):
    layout["title"] = "A different title for the same study"
    (project / validate.LAYOUT_PATH).write_text(json.dumps(layout))
    assert any("out of date" in i for i in validate.validate_layout_files(project))


def test_review_requires_accept_verdict(project):
    review = project / validate.REVIEW_PATH
    review.write_text("## Scientific\nSound.\n\nVerdict: revise\n")
    assert any("not accept" in i for i in validate.validate_review(project))
    review.write_text("## Scientific\nSound.\n\nVerdict: accept\n")
    assert validate.validate_review(project) == []
