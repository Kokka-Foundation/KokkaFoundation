"""The imrad vertical must load through Argus's own plugin checks."""
from __future__ import annotations

import pytest

pytest.importorskip("argus")


def test_contract_loads():
    from argus.core.vertical_contract import vertical_contract

    from kokka_imrad import stages

    contract = vertical_contract("imrad", stages)
    assert tuple(contract.stage_order) == ("scope", "layout", "review")
    assert contract.requires_independent_review is True


def test_entry_point_is_advertised():
    from argus.verticals._registry import refresh_vertical_plugins, vertical_plugin

    refresh_vertical_plugins()
    plugin = vertical_plugin("imrad")
    assert plugin is not None, "pip install -e research-agent registers the argus.verticals entry point"
    assert plugin.origin == "entry_point"
    assert "IMRaD" in plugin.purpose


def test_role_banners_load():
    from kokka_imrad.stages import role_banner

    for role in ("manager", "planner", "engineer", "reviewer"):
        assert len(role_banner(role)) > 200
    assert role_banner("scientist") == ""


def test_completion_hook_uses_validator(project):
    from kokka_imrad.stages import stage_completion_issues

    assert stage_completion_issues("scope", project) == ()
    assert stage_completion_issues("layout", project) == ()
    assert stage_completion_issues("review", project)  # no REVIEW.md yet
