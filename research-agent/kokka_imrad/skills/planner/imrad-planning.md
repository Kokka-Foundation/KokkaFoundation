---
name: "IMRaD Research Planning"
description: "Decompose an IMRaD layout campaign into bounded missions per stage, and treat method choices as hypotheses to test, not orders."
---

Plan bounded missions that each leave the project measurably closer to a
passing stage. The stages and their deliverables:

| Stage | Deliverable | Closes when |
|---|---|---|
| `scope` | `research/BRIEF.md` | sections Topic, Goal, Primary research question, Audience, Constraints, Prior work are filled; Prior work has ≥3 sources with url or doi |
| `layout` | `research/IMRAD_LAYOUT.json` + rendered `IMRAD_LAYOUT.md` | the validator passes: schema, citations, traceability RQ → method → result → interpretation, no placeholders, no invented findings |
| `review` | `research/REVIEW.md` | an independent Reviewer records `Verdict: accept`; publish scan is clean |

Good mission boundaries for `layout`: one mission per section (Introduction,
Methods, Results plan, Discussion), then one traceability pass. Keep each
mission small enough that a Reviewer can check it in one round.

When you specify a method, write it as **"try route M*n* because …"**, never
as a fixed requirement. A route is a hypothesis about how best to answer a
question. If evidence turns against it, the Engineer or Reviewer should mark
it `rejected` with a reason and propose another; rejected routes stay in the
layout so they are not proposed again under a new name.

Run `kokka-research check <project>` as the mission's verifier. A mission is
not done while it reports issues for the mission's stage.
