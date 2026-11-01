from __future__ import annotations

import pytest

from kokka_imrad import publish_check
from kokka_imrad.render import render_markdown


@pytest.mark.parametrize(
    "line,label",
    [
        ("key: AKIAABCDEFGHIJKLMNOP", "AWS access key"),
        ("token ghp_" + "a" * 36, "GitHub token"),
        ("ANTHROPIC sk-ant-" + "b" * 30, "API key"),
        ("contact jane.doe@example.org", "email address"),
        ("call 412-555-0134", "phone number"),
        ("see /home/alice/notes.md", "local path"),
        ("password = hunter2hunter2", "credential assignment"),
    ],
)
def test_publish_check_catches(line, label):
    assert publish_check.scan_text(line, "f") == [f"f:1: {label}"]


def test_publish_check_allows_ordinary_research_text():
    text = "Completion fell 12.5% in 2021 (n = 4,312). See https://doi.org/10.1000/x.1 and RQ1."
    assert publish_check.scan_text(text, "f") == []


def test_render_contains_every_section(layout):
    md = render_markdown(layout)
    for heading in ("## Research questions", "## Introduction", "## Methods", "## Results (planned)",
                    "## Discussion", "## References"):
        assert heading in md
    assert "https://doi.org/10.1000/example.2021.1" in md


def test_agent_permissions_are_scoped(tmp_path):
    from kokka_imrad.cli import PACKAGE_ROOT, write_agent_permissions

    path = write_agent_permissions(tmp_path)
    assert path.name == "settings.local.json"
    perms = __import__("json").loads(path.read_text())["permissions"]
    assert perms["defaultMode"] == "acceptEdits"  # never bypassPermissions
    assert "WebSearch" in perms["allow"] and "WebFetch" in perms["allow"]
    assert not any(rule == "Bash" or rule == "Bash(*)" for rule in perms["allow"])
    assert all(rule.startswith("Bash(kokka-research") or rule.startswith("Bash(python")
               for rule in perms["allow"] if rule.startswith("Bash"))
    assert f"Edit(/{PACKAGE_ROOT.as_posix()}/kokka_imrad/**)" in perms["deny"]
