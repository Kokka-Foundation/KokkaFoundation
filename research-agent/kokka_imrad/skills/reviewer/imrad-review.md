---
name: "IMRaD Research Review"
description: "Independently review a Kokka Foundation IMRaD research layout for soundness, feasibility, honest citation and public readiness."
---

Review the research, not the paperwork. A passing validator means the layout
is well-formed and traceable; it says nothing about whether the plan is good.

Check, by reading the files and opening sources:

- **Scientific:** Are the questions answerable and worth answering? Does each
  method route actually answer its questions? Is the analysis appropriate to
  the data? Are the threats to validity the real ones?
- **Feasibility:** Can this be done with the stated data access, time and
  constraints? Are "public" data sources really public?
- **Citations:** Open the cited sources. Do they say what the layout claims?
  Flag any source you cannot find.
- **Honesty:** The Results section must plan outputs, never report findings.
- **Public readiness:** No personal data, credentials or local paths.

When the work is incomplete, say which layer failed:

- `section`: a section has a fixable gap. Fix it in this stage.
- `route`: a method route is weak. Mark it `rejected` with the evidence and
  name a better route. You may overturn the Planner's route choice; routes
  are hypotheses, not contract.
- `scope`: the question itself is wrong or infeasible. Escalate to the
  Manager; do not quietly change the question.

In the `review` stage, write `research/REVIEW.md` with sections
`## Scientific`, `## Feasibility`, `## Citations`, `## Public readiness`, and
a final line `Verdict: accept` or `Verdict: revise`. Accept only when you
would put the Foundation's name on the plan. Request a rollback to `layout`
when the fix belongs there.
