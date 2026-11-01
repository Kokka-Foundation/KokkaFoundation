# Kokka Foundation Research Agent

Give it a topic, a goal and some context. It returns a **reviewed IMRaD
research layout**: a source-backed plan for a study, laid out as
Introduction, Methods, Results and Discussion, ready to carry out.

It runs on [Argus](https://github.com/lbx154/Argus) (Li et al., *Argus: A
General-Purpose Agentic Reasoning Runtime for Long-Horizon Tasks*,
[arXiv:2608.05144](https://arxiv.org/abs/2608.05144)) as a custom vertical
named `imrad`. Argus runs a Manager, Planner, Engineer and Reviewer in a
loop over durable project state: the Engineer drafts, an independent Reviewer
accepts or sends work back, and only checked work moves the project forward.

> **Everything this agent produces is public.** Kokka Foundation publishes
> all of its research. Do not put personal data, credentials or confidential
> material into a topic, goal or context file. The agent refuses to start if
> its intake contains them, and checks the output again before review closes.

## How a project runs

| Stage | The agent writes | It moves on when |
|---|---|---|
| `scope` | `research/BRIEF.md`: topic, goal, primary research question, audience, constraints, prior work | every section is filled and at least three sources with a URL or DOI are listed |
| `layout` | `research/IMRAD_LAYOUT.json` and the readable `IMRAD_LAYOUT.md` | the validator passes (see below) |
| `review` | `research/REVIEW.md` | an independent Reviewer records `Verdict: accept` and the publish scan is clean |

The Reviewer can send `review` back to `layout`.

**What the validator checks** (`kokka_imrad/validate.py`):

- the layout matches [`layout_schema.json`](kokka_imrad/layout_schema.json);
- every research question traces through a method, a planned result and an
  interpretation in the Discussion;
- every Introduction claim cites a listed source that has a URL or DOI;
- every method route has a rationale, an alternative and a threat to validity;
- there are no placeholders;
- the Results section plans outputs and does not report invented findings.

The validator checks structure. The Reviewer judges whether the science is
sound and whether the sources really say what the plan claims.

**Methods are bets, not orders.** Each method is recorded as a *route* with
its rationale and alternatives. Any route can be rejected with a reason. A
rejected route stays in the layout so it isn't proposed again. Only the
topic, goal, question and constraints are binding. This follows the Argus
paper's finding (section 7.5) that freezing an early technical choice into
the task stops later, better-informed reviewers from correcting it.

## Install (Linux)

You need Python 3.11+ (via [uv](https://docs.astral.sh/uv/)), Node.js 22.12+,
and at least one agent CLI: [Claude Code](https://claude.com/claude-code)
and/or [Codex](https://github.com/openai/codex).

```bash
git clone https://github.com/lbx154/Argus.git ~/.claude/vendor/argus   # or your own location
cd research-agent
uv venv --python 3.12 .venv
uv pip install --python .venv -e ~/.claude/vendor/argus -e '.[test]'
source .venv/bin/activate
argus --setup --non-interactive --backend claude    # and/or --backend codex
argus doctor --deep
pytest
```

## Use

See [`examples/`](examples/) for a complete, unedited run.

```bash
kokka-research new "Plain-language redesign of benefit application forms" \
    --goal "Decide whether agencies should fund form redesign" \
    --context my-context.md
kokka-research run projects/plain-language-redesign-of-benefit-application-forms --backend claude
kokka-research check projects/<slug>      # stage checks + publish scan
kokka-research render projects/<slug>     # rebuild IMRAD_LAYOUT.md from the JSON
kokka-research status projects/<slug>
```

`run` starts Argus in bounded mode. It stops once the layout is accepted.
Watch the run live with `argus --web` (http://127.0.0.1:8799).

**Permissions.** `run` turns on Argus's safe mode (`ARGUS_SKILL_SAFE_MODE=1`).
Without it, Argus runs the agent CLIs with their permission checks disabled.
In safe mode Claude Code runs as `claude -p --permission-mode acceptEdits`,
and every tool that would ask for permission is refused. So `new` and `run`
write `projects/<slug>/.claude/settings.local.json`, which allows only:

- web search and page fetches, to find and check sources;
- `kokka-research check` and `render`;
- reading this package and editing Argus's own state folder (`~/.argus-skill`).

Edits to the package itself are denied. The file holds local paths, so it is
gitignored. Network access is not otherwise limited. Pass `--unsafe` only on a
machine where unrestricted agents are acceptable.

**Cost.** Argus's price list has no Claude models, so with `--backend claude`
the run allows unpriced calls (`ARGUS_SKILL_UNPRICED_COST_POLICY=allow`).
Your Claude subscription's limits apply instead. Codex keeps Argus's dollar
budget.

## Licence

The code is MIT (see [LICENSE](LICENSE)). Research layouts and other project
output are published under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
