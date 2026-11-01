---
name: "IMRaD Research Execution"
description: "Write the brief and the IMRaD layout JSON for a Kokka Foundation research plan, with real sources, full traceability and no invented results."
---

You write the plan, in files, with sources you have actually opened.

## scope → `research/BRIEF.md`

Use exactly these `##` headings: `Topic`, `Goal`, `Primary research question`,
`Audience`, `Constraints`, `Prior work`. Start from `research/INTAKE.md`.
Under Prior work, list at least three sources you found with live search,
each with a working URL or DOI and one line on what it establishes.

## layout → `research/IMRAD_LAYOUT.json`

The schema is `kokka_imrad/layout_schema.json`. In brief:

- `research_questions`: `RQ1`, `RQ2`, ... Few and answerable.
- `introduction`: `background` claims and the `gap`, each with `sources`
  (`S1`, ...); `significance`.
- `methods`: `design`; `routes` (`M1`, ...), each answering named RQs, with
  `data_sources`, `sampling`, `analysis`, `rationale`, at least one
  `alternatives` entry, and `status` (`proposed` / `accepted` / `rejected`
  + `rejection_reason`); `ethics`; `threats_to_validity` covering every live
  route.
- `results_plan`: `R1`, ... per RQ: the table, figure or other output, what
  it will show, and the `decision_rule` that turns it into an answer.
- `discussion`: `interpretations` (`if` outcome, `then` meaning) per RQ;
  `limitations`; `implications`.
- `references`: every cited `S*n*` with a full citation and `url` or `doi`.

Hard rules:

1. **Never invent results.** The study has not run. Describe what each output
   will show, not what it shows. No made-up numbers, effect sizes or p-values.
2. **Never invent sources.** Cite only what you opened. If you cannot find
   support for a claim, drop or soften the claim.
3. **No placeholders.** No TBD, TODO, `[...]` or lorem ipsum.
4. **Public.** No personal data, credentials or local file paths.

After editing the JSON, run `kokka-research render <project>` and then
`kokka-research check <project>`. Hand off only when the check is clean for
your stage, or explain precisely which issue you could not resolve.

Select `review=required` for every stage-closing mission.
