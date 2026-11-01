# Worked example

`urban-tree-canopy-heat/` is the unedited output of one real run of the agent
with `--backend claude`, started on 2026-10-31 with:

```bash
kokka-research new "Urban tree canopy and summer land-surface temperature in mid-sized US cities" \
    --goal "Help mid-sized city governments decide where tree planting would most reduce summer heat" \
    --context ctx.md --slug urban-tree-canopy-heat
kokka-research run projects/urban-tree-canopy-heat --backend claude
```

What happened, from Argus's stage history:

1. `scope`: the agent wrote `research/BRIEF.md` and checked its sources (`research/SOURCE_CHECK.md`).
2. `layout`: it wrote `research/IMRAD_LAYOUT.json` and rendered `IMRAD_LAYOUT.md`.
3. `review`: the first independent reading asked for three substantive changes,
   so Argus rolled the project back to `layout`.
4. The layout was revised, re-admitted, and a second reading recorded
   `Verdict: accept` (`research/REVIEW.md`).

The result has 5 research questions, 14 method routes (7 accepted, 7 rejected
and kept with their reasons), 10 planned results and 8 references.
`kokka-research check examples/urban-tree-canopy-heat` passes every stage and
the publish scan. The three journal DOIs were resolved by hand and match their
citations.

This is a plan for a study. It reports no results.

Licence: CC BY 4.0.
