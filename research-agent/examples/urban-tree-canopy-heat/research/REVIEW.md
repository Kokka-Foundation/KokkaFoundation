# A second reading of the plan

Read 2026-11-01, against `research/IMRAD_LAYOUT.json`, its rendered Markdown, and
`research/BRIEF.md`. This file, like the rest of the project, is public.

## Why there is a second reading

An earlier reading of this plan, on the same day, asked for changes rather than
accepting it. It named three substantive ones and two smaller ones:

1. The rule in R5 that decided whether a city received an ordering of its blocks
   required that the interaction form be the adopted model. That condition was to
   be replaced by the measurement — the spread of predicted cooling and the
   agreement between folds — under whichever form was adopted; and four passages
   that asserted, as a general truth, that any ordering from an additive fit is a
   monotone re-expression of the canopy layer were to be narrowed.
2. The plan asked six times what cooling "a fixed increment of canopy" would
   imply and never said how large the increment was, which left the half-degree
   floor in R5 — the only absolute bar in the design — with no scale. The size
   was to be stated and justified. In the same place, R4 forbids reading a fitted
   value outside the canopy range a city occupies, while R5 and R6 applied the
   increment to every cell, including cells the increment carries past that
   range; what happens to those cells was to be said.
3. The 120 m analysis cell was argued partly from a near-surface air-temperature
   result measured by vehicle traverse in Portland. That transfer was to be
   narrowed to grounds for working above the native 30 m cell, leaving the
   instrument's own 100 m thermal footprint as the argument that fixes the number.

The two smaller ones: name which Landsat missions M2 will use and what is known
of each one's crossing hour, and record for each candidate city whether it
carries forestry or sustainability staff with a planting budget, as the selection
step already records whether it has its own canopy mapping.

This reading tests each of those against the revised plan rather than taking the
repair on its word, and satisfies itself again about the things the first reading
found sound.

## What I could reach

Three kinds of retrieval, and I say what each returned, because a second reading
that inherits the first one's sources has not checked anything.

A shell was available this time. It was not available during either earlier
reading, so for the first time the checking command could be run directly rather
than reasoned about; its output is quoted in full below.

Web search worked. A query for the Jung, Dyson and Alberti paper returned the
article with its journal, volume and article number and a bibliography entry
listing its five reported results; a second query, restricted to the survey's and
the space agency's own domains, returned the Landsat 8 orbital figures quoted
from the mission page itself.

Page fetching worked, with one exception. The space agency's Landsat 9 mission
page — the source added during the repair, and the one carrying claims no earlier
reading of mine had seen — opened directly, and I read it. The registration
record for the Jung paper opened and I read it. The survey's Landsat 8 page timed
out on three attempts in this session, from the general fetching tool each time;
the project's own fetching utility was again not importable. For that one page I
fell back on the domain-restricted search, which returned the page's own sentence
verbatim, together with the space agency's separate Landsat 8 quick-facts table.
That is weaker than opening the page and I record it as such, though the two
agree and the figures are not in doubt.

The two spot-checks the plan most depends on:

The Landsat 9 mission page gives the equatorial crossing as nominally 10:12 a.m.
plus or minus five minutes on the descending node, a temporal resolution of 16
days, the constellation observing the same location every 8 days, and the
thermal instrument at 100 m resampled to 30 m. The plan's sixth background claim
says exactly that, and M2's restriction to the two current missions rests on it.
Every element of it holds against the page.

The registration record for the Jung paper gives the title the layout uses, the
three authors in that order, the journal, volume 57, article 126930, published
2021. The bibliography entry returned by search lists the paper's results in the
order the layout's two background claims draw on them: surface temperature rising
with development level and falling with canopy cover, the cooling depending on
development level and on existing canopy cover, a nonlinear threshold pattern,
and canopy compactness not significant. Both background claims are the paper's
own.

Searching for the Landsat 8 crossing hour also turned up an older gallery page of
the survey's giving 10:00 a.m. plus or minus fifteen minutes, against the mission
page's 10:12 plus or minus five. That spread is not new: `research/SOURCE_CHECK.md`
already met it, recorded three published values with their provenance, and settled
on the mission page's figure. I reached the same place independently and have
nothing to add to it.

## The three substantive changes

### The condition that decides whether a city gets an ordering

Met, and met in the way that was asked rather than by softening the sentence.

R5's rule now opens: an ordering is offered when two measured conditions hold
together, whichever of the three forms was adopted. The city must discriminate —
the ninetieth-to-tenth-percentile spread of predicted cooling must reach half a
degree Celsius — and it must be stable, the median fold-to-fold disagreement no
more than a third of that spread. The sentence "no condition is placed on which
model form was adopted" is there in as many words, and the additive linear case
is excluded by arithmetic rather than by rule: the cooling it predicts is one
number in every cell, so its spread is exactly zero and no positive floor can be
reached. That is the self-exclusion the first reading pointed to, now doing the
work the model-form condition used to do.

The compensating statement is in place too. Where an additive smooth is adopted
and an ordering is offered, R5 publishes the rank agreement between that ordering
and the ordering by canopy cover alone, and R6 prints it beside the map with a
caption saying plainly, where the agreement is near perfect, that the sequence of
blocks could be read off the canopy layer and that what the map adds is the
magnitude attached to each. So the warning the old rule was protecting survives,
and the quantity an office cannot get elsewhere is no longer withheld with it.

The reasoning now agrees with itself. M5's rationale insists the decision turns on
magnitudes because an office "acts on how much cooling a block is said to deliver
and not only on where the block sits in a list"; R5's rule no longer contradicts
that three paragraphs later. The two passages that could not both be right now say
the same thing.

### The passages that overstated what an additive fit implies

Met, and the repair went past the four passages that were named.

The narrowed form reads: under an additive smooth *whose marginal cooling runs
monotonically across the canopy range the city occupies*, the sequence of blocks
is the canopy sequence; where the curve bends back inside that range, it is not.
I checked the algebra rather than accepting the phrasing. If the predicted cooling
for a cell of canopy c is f(c + d) − f(c) for the fixed increment d, its
derivative in c is f′(c + d) − f′(c), which keeps a constant sign exactly when f′
is monotone. So the narrowed claim is true where it is now asserted and false
where it is now withdrawn, which is the whole of what was wrong before.

Searching both the structured layout and the rendered Markdown, the old
unconditional wording returns no match in either file. Seven passages now carry
the corrected claim: the last alternative under M4, M5's rationale, M5's last
alternative, the tenth threat to validity, the two RQ2 interpretations that bear
on it, and the fifth limitation — which reaches the same place by a different
route, describing what each of the three forms can vary the predicted cooling
with rather than asserting anything about re-expression. Three of those seven were
not on the list and carried the same error; narrowing them too was right.

One sentence in that group deserves singling out because it is the one most likely
to be read carelessly: the interaction form is still described as the only form
under which predicted cooling varies for a reason beyond the block's own canopy
cover. That is true, and it is now a description of the three forms rather than a
rule about who gets a map.

### The size of the canopy increment, and the floor's scale

Met, and justified rather than asserted.

The increment is declared once in the design, in advance: ten percentage points
of canopy cover added to whatever a cell already carries. Three reasons are given,
and what matters about all three is that none of them requires knowing where the
cities' canopy cover actually lies — which is what keeps the declaration
compatible with fixing every rule before the temperature data are examined, the
difficulty the first reading raised. It is one bin's width on the canopy axis of
the ten by ten lattice M3 already uses, so the design does not carry two step
sizes for the same axis. It is a quarter of the forty percentage points of canopy
range R1 requires a city to occupy before it passes, so in any passing city the
increment is small against the range over which the fit is supported. And it sits
well below the 47 per cent canopy level Elmes and colleagues report, so adding it
to a sparsely canopied block does not by itself carry that block across the one
landmark this study borrows from the literature. All three check out against the
rules they refer to.

The floor now has a scale a reader can argue with. A 120 m cell covers 1.44
hectares, so ten percentage points is about 1,400 square metres of additional
crown over a block — the arithmetic is right — which the plan reads as what a
street-tree planting along a block's frontages would add once grown, over a decade
or two. That reading is labelled a declared interpretation and not a measured one,
with the explicit note that no opened source fixes how much crown a planting
delivers or how long it takes, and that nothing in the analysis depends on it.
That is the correct way to supply a scale without inventing a source for it. Half
a degree of mid-morning surface cooling for roughly 1,400 square metres of new
crown on a 1.44 hectare block is now a bar a reader can call lenient or demanding.

The design also states, beside the floor, that the floor is not equally stringent
under every form: proportional to the increment under the interaction form, and
following the curvature of the fitted curve across the increment under an additive
smooth, which is no fixed factor. R5 accordingly reports its pass-or-fail outcome
at 0.25, 0.5 and 1.0 degrees Celsius as well as at the declared floor, so the
invitation to substitute a different bar can actually be taken up without anything
being refitted. The first reading suggested that; it was taken up.

### Cells the increment carries out of the protected range

Met, and handled more carefully than was asked.

M5 identifies those cells before anything else is computed — a cell qualifies if
its canopy cover plus the increment exceeds the occupied canopy range at its own
impervious level — and they take no part in either the spread or the fold
disagreement. Their share is reported. R5's table carries that share as a column.
R6 draws them unplaced, in the same shade it keeps for cells outside the
common-support region and cells whose folds disagree too far, with the legend
naming all three reasons and the count under each, so a block the study cannot
place is visible as unplaced and a reader can see why.

Beyond that, M5 now says what the exclusion does to the quantity that follows: the
excluded cells are the high-canopy ones, under a saturating curve those carry the
smallest predicted cooling, so removing them lifts the tenth percentile and
narrows the very spread the floor stands over; under the interaction form the
direction is less predictable, since the exclusion is made on canopy while the
spread comes from pavement. The share is therefore printed beside the spread
rather than in a note. That reasoning is sound, and it is worth adding what
follows from it: because the stability bar is a third of the same spread,
narrowing the spread tightens that bar as well. Both conditions become harder to
meet, so the exclusion can only cost a city an ordering, never manufacture one.
The design errs in the safe direction here.

## The smaller four

**The missions and their hours.** Met. M2 now draws only on Landsat 8 and Landsat
9 scenes, and says why: the hour is what makes this a mid-morning study and the
hour is sourced for exactly those two. Each crossing is given with the page it
came from — the mission page's 10:12 plus or minus five minutes for Landsat 8, the
same nominal crossing on the descending node with a 16-day temporal resolution for
Landsat 9, the two together observing a location every 8 days. For the product's
earlier missions the plan says no page opened here states a crossing hour, so any
such scene inside the window is set aside and the number set aside is reported per
city. The eighth source, the Landsat 9 mission page, was added for this and I
confirmed it myself. The claim that every temperature in the study is a
mid-morning value is now sourced for every scene that can enter the table.

**The forestry capacity of each candidate city.** Met. The selection step records,
for every candidate, whether it carries a forestry or sustainability post with a
planting budget to direct, naming the department page or adopted budget document
the determination came from, alongside the existing record of whether the city
already publishes a canopy map from its own flights. R1 carries both, with their
sources, in the same row as the city's population and contrast axis. Both bounds
of the population band are now things the design observes and reports as holding
or failing rather than assumptions it leans on; the design paragraph says so in
those terms, and the sentence that a candidate failing the second "has no office
of the kind this work is written for, and saying so is part of showing whom the
eventual claim serves" is the right conclusion to draw from it.

**The variance inflation gloss.** Met. R1 still records the factor as a backstop,
but now "less firmly than the arithmetic for two predictors alone would suggest".
The two-predictor equivalence is kept and correctly stated — a factor below 5 is a
canopy-impervious correlation below 0.894 — and is then confined to the two
centred main effects, with the point made that the bar applies to every term in
the three-term model and that the term deciding whether RQ2 can be asked is the
interaction, whose inflation after centring turns on the shape of the joint
distribution rather than on the correlation alone. It may bind more often than the
gloss implied, and which term triggered it is reported whenever it does. M3 was
changed to match: it now computes the factor for every term, "so that the
identifiability of the interaction is measured and not only that of the two main
effects".

**Which secondary analyses survive.** Met, and more fully than the first reading
asked. The design fixes the order in which the four give way rather than leaving
it to whatever is left in the last fortnight. The opposite assembly order cannot
be dropped, because R1 already makes a city's passing conditional on the two
orders agreeing — which is the reason the first reading gave for the same
conclusion. The 240 m recomputation cannot be dropped in any city offered an
ordering, since it is the only check that tells a spread between blocks from the
instrument's own footprint sharing. The two re-reportings of the association give
way, the raised scene count first and the canopy-stability subset second. Both
threats those re-reportings answer now carry the same statement: if the check is
dropped, the threat is reported as unaddressed rather than left looking checked.
That last clause is what keeps the concession honest.

## What I satisfied myself about again

**No planned result reads as a finding.** Every output in the results plan
describes what it will contain; every interpretation is written as a condition and
what would follow from it. I looked particularly at the numbers that are new since
the first reading, since that is where an invented result would most easily have
entered. Ten percentage points is a declared parameter. The 1.44 hectares and the
1,400 square metres are arithmetic from the cell size. The 0.25 and 1.0 degree
levels are declared alternative bars. The 8-day constellation interval is sourced
to the Landsat 9 page I opened. The decade-or-two horizon is explicitly marked as
a declared interpretation with no source behind it and nothing depending on it.
None of these is presented as something the study has observed, and the older
numbers — 47 per cent, 10:12 a.m., 100 m, 30 m, the span from 1985 to 2025 — still
come from the opened sources.

**Every route set aside still carries its reason, and the reasons are arguments.**
The seven rejected routes are unchanged and each still states why. M8 falls on the
identification argument that smoothly varying omitted structure manufactures a
varying coefficient and nothing in that output separates the two cases. M9 on the
reachable cities being the ones that least need the method. M10 on design weights
dressing three to five cities in a precision they do not have. M11 on the
selection variable being the outcome. M12 on relabelling a surface quantity as an
air one. M13 on a borrowed multiplier being wrong in a way that varies with the
thing being ranked. M14 on the failing cities being the informative ones for this
audience. Each live route's alternatives name where the set-aside version is
carried, and every pointer resolves.

**The rendered Markdown is in step with the structured layout.** I counted seven
fragments distinctive to the repaired passages in each file and the counts match
exactly, fragment by fragment: the declared increment, the crown area, the phrase
releasing R5's rule from the model form, the narrowed scale sentence, the three
reporting levels for the floor, the forestry-post record and the bend-back
conditional.

**The 120 m cell.** The third substantive change is met. The design now opens the
paragraph with the instrument — both satellites carrying their thermal bands at a
native 100 m while the product is delivered at 30 m, and 120 m being the smallest
multiple of the delivered grid that reaches that footprint — and says that
argument lands on 120 m by itself and is the binding one. The Portland result is
demoted in the following paragraph to a reason to work above the native cell, with
the reason the two scales need not coincide stated plainly: the scale at which
canopy best predicts near-surface air temperature is set by how far air mixes and
is shaded upwind of a sensor, the scale at which canopy relates to a radiometric
surface temperature by what the instrument sees inside its footprint. The
buffer-against-partition mismatch is kept, and the inscribed-circle coincidence is
said to speak to extent rather than to the quantity. The paragraph closes by
turning the plan's own discipline on itself, which is exactly where it was not
being turned before. The ninth threat carries the same narrowing, and the 240 m
recomputation is now read as a sensitivity to scale as well as to footprint
sharing, with the note that coarsening moves both together and the recomputation
cannot attribute a change to either.

## One wording point that changes nothing

The eighth threat to validity, on the risk of fitting noise when choosing between
model forms, says "the two forms are fixed in advance" where M4 and R3 both speak
of three. Read in context it means the two shapes of the canopy term, linear
against smooth, which is what that threat is about, and the rule it points to in
R3 covers all three forms correctly — the interaction form must beat the better of
the two additive ones on out-of-sample error. No rule changes either way. I note
it because a reader counting forms will trip on it, not because anything in the
design turns on it.

## The checking command

Run on the project with the previous reading still in place, `kokka-research
check .` reported:

```
[pass] scope
[pass] layout
[FAIL] review
    - research/REVIEW.md: verdict is 'revise', not accept
[pass] publish
```

Run again with this reading in place, it reported:

```
[pass] scope
[pass] layout
[pass] review
[pass] publish
```

This is the first time in this project that the command has been run directly
rather than reasoned about, both earlier readings having had no shell available.
The `publish` line is the public-readiness scan, which the command runs over every
text file in the research directory; it passed in both runs and reported nothing.
The `review` line failed in the first run for the one reason a review stage can
fail while everything else is clean — the previous reading asked for changes, and
the stage is defined to pass only on an accepting one. With the repairs made and
this reading recording that they hold, it passes.

A third run, on 1 November 2026, finds the plan where this reading left it.
`kokka-research check .` — the installed form of the same entry point that
`python -m kokka_imrad.cli` reaches, given the same project — reported
`[pass] scope`, `[pass] layout`, `[pass] review` and `[pass] publish`, with
nothing listed beneath any of them. It was run twice that day, once before this
paragraph was written and once after, since the paragraph changes a file the
command reads; both runs reported those same four lines. The module invocation
was not permitted in the session that made the run, so the installed command is
the form quoted here.

## Where this leaves the plan

Each of the three substantive changes was made, and made at the place the argument
actually lived rather than at the sentence that stated it: the rule in R5 now
turns on two measured quantities, the increment is declared with reasons that do
not require seeing the data, and the analysis cell is argued from the instrument.
Each of the two smaller ones was made. Three further passages carrying the same
overstatement as the four that were named were found and narrowed. Two of the
first reading's suggestions that were offered rather than required — reporting the
floor at nearby levels, and fixing which secondary analyses give way — were taken
up with reasons attached. Nothing I checked was repaired in word only, and I found
no new problem introduced by the repairs; the one wording point above predates
them and changes no rule.

What held in the first reading still holds. The questions are few and answerable
and staged so the study can fail early and say so. No planned result reads as a
finding. Every set-aside route carries an argument. The narrowing to a mid-morning
surface temperature runs through the title, the questions, the ethics, every
output and two rejected routes, and is stated as the boundary of what the study is
about rather than as a caveat on a general result — which remains the part of this
plan I would least want altered.

A reader who set out to run RQ2 as written could now do so. That was the thing
standing in the way last time.

Verdict: accept
