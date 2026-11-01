"""`kokka-research`: start, run and check IMRaD layout campaigns on Argus.

    kokka-research new "Topic" --goal "..." [--context ctx.md]
    kokka-research run projects/<slug> --backend claude|codex
    kokka-research check projects/<slug> [--stage scope|layout|review]
    kokka-research render projects/<slug>
    kokka-research status projects/<slug>
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

from . import publish_check, validate
from .render import render_markdown

VERTICAL = "imrad"
BACKENDS = ("claude", "codex")
DEFAULT_PROJECTS = Path(__file__).resolve().parents[1] / "projects"


def _slug(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:60].rstrip("-") or "project"


def _intake(topic: str, goal: str, context: str) -> str:
    return (
        f"# Research intake\n\n"
        f"Opened {date.today().isoformat()}. This file and everything the agent writes in this "
        f"project will be published.\n\n"
        f"## Topic\n\n{topic.strip()}\n\n"
        f"## Goal\n\n{goal.strip()}\n\n"
        f"## Context\n\n{context.strip() or 'No further context was given.'}\n"
    )


def _objective(topic: str) -> str:
    return (
        f"Using the `{VERTICAL}` vertical, produce a reviewed IMRaD research layout for: {topic.strip()}\n\n"
        f"Start from research/INTAKE.md. Work through the stages scope, layout and review. "
        f"The campaign is complete when research/REVIEW.md records 'Verdict: accept' and "
        f"`kokka-research check .` reports no issues. This is a plan for a study: do not "
        f"invent results or sources. All output is public.\n"
    )


PACKAGE_ROOT = Path(__file__).resolve().parents[1]


def _agent_permissions(project: Path) -> dict:
    """Claude Code permissions for the agents Argus starts in this project.

    In safe mode Argus runs `claude -p --permission-mode acceptEdits`. Headless,
    every tool that would prompt is denied, so without these rules the agents
    cannot search the web, read the schema and role skills, or run the checker.
    This grants exactly those and nothing broader: edits stay auto-accepted only
    inside the project and Argus's own state folder; the package is read-only.
    """
    package = PACKAGE_ROOT.as_posix()
    argus_state = (Path.home() / ".argus-skill").as_posix()
    return {
        "permissions": {
            "defaultMode": "acceptEdits",
            "additionalDirectories": [argus_state, package],
            "allow": [
                "WebSearch",
                "WebFetch",
                "Bash(kokka-research check:*)",
                "Bash(kokka-research render:*)",
                "Bash(python -m argus.tools.web_search:*)",
                "Bash(python -m argus.tools.web_source:*)",
                "Bash(python3 -m argus.tools.web_search:*)",
                "Bash(python3 -m argus.tools.web_source:*)",
            ],
            "deny": [
                f"Edit(/{package}/kokka_imrad/**)",
                f"Edit(/{package}/.venv/**)",
                f"Edit(/{package}/pyproject.toml)",
            ],
        }
    }


def write_agent_permissions(project: Path) -> Path:
    """Write the permissions to the project's gitignored settings.local.json."""
    path = project / ".claude" / "settings.local.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(_agent_permissions(project), indent=2) + "\n", encoding="utf-8")
    return path


def cmd_new(args: argparse.Namespace) -> int:
    context = Path(args.context).read_text(encoding="utf-8") if args.context else ""
    intake = _intake(args.topic, args.goal, context)
    leaks = publish_check.scan_text(intake, "intake")
    if leaks:
        print("Refusing to start: the intake would publish private material.", file=sys.stderr)
        print("\n".join(leaks), file=sys.stderr)
        return 1

    project = Path(args.projects_dir) / (args.slug or _slug(args.topic))
    if project.exists():
        print(f"{project} already exists; pick another --slug", file=sys.stderr)
        return 1
    (project / "research").mkdir(parents=True)
    (project / "research" / "INTAKE.md").write_text(intake, encoding="utf-8")
    (project / "OBJECTIVE.md").write_text(_objective(args.topic), encoding="utf-8")

    from argus.skills.vertical_select import persist_vertical

    persist_vertical(project, VERTICAL, start_stage="scope")
    write_agent_permissions(project)
    print(f"Created {project}")
    print(f"Next: kokka-research run {project} --backend claude   (or --backend codex)")
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    project = Path(args.project).resolve()
    if not (project / "OBJECTIVE.md").is_file():
        print(f"{project} is not a kokka-research project (no OBJECTIVE.md)", file=sys.stderr)
        return 1
    argus = shutil.which("argus")
    if argus is None:
        print("argus is not on PATH; activate research-agent/.venv first", file=sys.stderr)
        return 1
    if not args.unsafe:
        write_agent_permissions(project)
    env = dict(os.environ)
    # Run agent CLIs inside Argus's bubblewrap sandbox instead of with
    # permission checks disabled (Argus's default). --unsafe opts out.
    env.setdefault("ARGUS_SKILL_SAFE_MODE", "0" if args.unsafe else "1")
    if args.backend == "claude":
        # Argus's price catalog has no Claude models, so its default "block"
        # policy refuses every Claude call as unpriced. Claude Code bills the
        # user's own subscription, whose limits apply instead. Codex keeps
        # Argus's USD budget guard.
        env.setdefault("ARGUS_SKILL_UNPRICED_COST_POLICY", "allow")
    # Argus keys a session by the git remote, so every project in this repo
    # would share one state folder (stages, questions, memory). Give each
    # project its own session: --new the first time, --resume after.
    session = _project_session(project)
    session_args = ["--resume", session] if session else ["--new"]
    command = [
        argus, "--daemon-fg", *session_args, "--continuous", "--bounded",
        "--objective-file", str(project / "OBJECTIVE.md"),
        "--backend", args.backend,
    ]
    print("$ " + " ".join(command))
    return subprocess.call(command, cwd=project, env=env)


def _project_session(project: Path) -> str | None:
    """The newest Argus session whose working directory is this project."""
    from argus.core.session import list_sessions

    target = str(project.resolve())
    for meta in list_sessions():  # newest-active first
        if (meta.workdir or meta.cwd) == target:
            return meta.id
    return None


def cmd_render(args: argparse.Namespace) -> int:
    project = Path(args.project)
    data, issues = validate.load_layout(project)
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    (project / validate.LAYOUT_MD_PATH).write_text(render_markdown(data), encoding="utf-8")
    print(f"Rendered {project / validate.LAYOUT_MD_PATH}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    from .stages import STAGE_ORDER, stage_completion_issues

    project = Path(args.project)
    stages = [args.stage] if args.stage else list(STAGE_ORDER)
    report: dict[str, list[str]] = {s: list(stage_completion_issues(s, project)) for s in stages}
    report["publish"] = publish_check.scan_tree(project / "research")
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for name, issues in report.items():
            print(f"[{'pass' if not issues else 'FAIL'}] {name}")
            for issue in issues:
                print(f"    - {issue}")
    return 1 if any(report.values()) else 0


def cmd_status(args: argparse.Namespace) -> int:
    argus = shutil.which("argus")
    if argus is None:
        print("argus is not on PATH; activate research-agent/.venv first", file=sys.stderr)
        return 1
    return subprocess.call([argus, "--status", "--project-root", str(Path(args.project).resolve())])


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="kokka-research", description="Kokka Foundation IMRaD research agent (on Argus)")
    sub = parser.add_subparsers(dest="command", required=True)

    new = sub.add_parser("new", help="start a project from a topic, goal and context")
    new.add_argument("topic")
    new.add_argument("--goal", required=True, help="what the research is for")
    new.add_argument("--context", help="path to a Markdown/text file with background and constraints")
    new.add_argument("--slug", help="project folder name (default: from the topic)")
    new.add_argument("--projects-dir", default=str(DEFAULT_PROJECTS))
    new.set_defaults(func=cmd_new)

    run = sub.add_parser("run", help="run the Argus loop until the layout is accepted")
    run.add_argument("project")
    run.add_argument("--backend", choices=BACKENDS, required=True)
    run.add_argument("--unsafe", action="store_true", help="run agents without Argus's sandbox")
    run.set_defaults(func=cmd_run)

    check = sub.add_parser("check", help="run the deterministic stage checks and publish scan")
    check.add_argument("project")
    check.add_argument("--stage", choices=("scope", "layout", "review"))
    check.add_argument("--json", action="store_true")
    check.set_defaults(func=cmd_check)

    render = sub.add_parser("render", help="regenerate IMRAD_LAYOUT.md from IMRAD_LAYOUT.json")
    render.add_argument("project")
    render.set_defaults(func=cmd_render)

    status = sub.add_parser("status", help="show the Argus campaign status")
    status.add_argument("project")
    status.set_defaults(func=cmd_status)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
