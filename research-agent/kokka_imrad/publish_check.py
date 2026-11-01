"""Public-readiness scan. All Kokka Foundation research is published, so
nothing private may land in a project's files.

Blocks on credentials and tokens, personal contact details, and absolute
local paths. It is deliberately strict: a false positive costs a rewrite, a
false negative publishes a secret.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

TEXT_SUFFIXES = {".md", ".json", ".txt", ".csv", ".tsv", ".yaml", ".yml", ".tex", ".bib", ".py", ".html"}

PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("API key", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("credential assignment", re.compile(
        r"(?i)\b(?:api[_-]?key|secret|password|passwd|token)\b\s*[:=]\s*['\"]?[A-Za-z0-9_\-/+]{12,}")),
    ("email address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("phone number", re.compile(r"(?<![\d.])(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?![\d.])")),
    ("local path", re.compile(r"(?:/home/|/Users/)[A-Za-z0-9._-]+/|[A-Za-z]:\\Users\\")),
)


def scan_text(text: str, where: str) -> list[str]:
    findings: list[str] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for label, pattern in PATTERNS:
            if pattern.search(line):
                findings.append(f"{where}:{lineno}: {label}")
    return findings


def scan_tree(root: Path) -> list[str]:
    if not root.exists():
        return []
    files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
    findings: list[str] = []
    for path in files:
        if path.suffix.lower() not in TEXT_SUFFIXES or any(part.startswith(".") for part in path.parts[-3:-1]):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        findings.extend(scan_text(text, str(path.relative_to(root.parent if root.is_file() else root))))
    return findings


def main(argv: list[str] | None = None) -> int:
    targets = [Path(a) for a in (argv if argv is not None else sys.argv[1:])] or [Path(".")]
    findings = [f for t in targets for f in scan_tree(t)]
    for finding in findings:
        print(finding)
    print(f"publish check: {'FAIL' if findings else 'pass'} ({len(findings)} finding(s))")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
