# Research brief

Opened 2026-11-01. This file and everything else written in this project is public.

## Topic

Urban tree canopy and summer land-surface temperature in mid-sized US cities.

## Goal

Help mid-sized city governments decide where tree planting would most reduce
summer heat.

## Primary research question

Across mid-sized US cities, how strongly is neighbourhood-scale tree canopy
cover associated with summer daytime land-surface temperature once impervious
surface cover is held constant, and does that association hold steadily enough
within a single city to rank candidate planting areas by the cooling they can
be expected to deliver?

The question is answerable from public data alone. Summer daytime surface
temperature comes from the Landsat Collection 2 Level-2 surface temperature
product, which the US Geological Survey distributes without restriction for
Landsat 4 through 9. Canopy cover comes from the National Land Cover Database
tree canopy cover layer, which is published at 30 m for the conterminous United
States as an annual series. Impervious cover comes from the companion National
Land Cover Database layer. All three are national products at the same 30 m cell
size, so a small team can put them on a common grid for a handful of cities, fit
the association, and test its steadiness within four months without acquiring
any new observations.

## Audience

The reader is a forestry or sustainability office in a mid-sized US city —
the staff who hold the planting budget and choose each season's planting sites.

The decision the work serves is where to direct planting to reduce summer heat.
Such an office typically plants a few hundred to a few thousand trees a year and
must choose between candidate streets, blocks or neighbourhoods. This study is
meant to tell them which of those candidates sit where added canopy is
associated with the largest reduction in summer surface temperature, and —
just as important — whether the evidence is strong enough to rank sites at all,
or only strong enough to say that canopy and heat are related city-wide. A
city-wide average that cannot discriminate between blocks would not serve this
decision, and the study should be able to report that outcome honestly.

## Constraints

The work has about four months from start to written results. That is enough to
assemble national raster products for a small set of cities and fit a
well-specified model, but not enough to run a field campaign, build a
city-specific canopy map, or iterate over many modelling approaches.

The team is small. The design must therefore lean on data that arrive ready to
use and on analysis that one or two people can carry out and check, rather than
on bespoke processing that needs several specialists.

Only public data may be used. Every input must be downloadable at no cost and
re-downloadable by the reader, which rules out proprietary imagery, purchased
parcel data and anything held under a city licence that cannot be republished.

There is no city-specific LiDAR. Canopy must come from the national 30 m
product rather than from the sub-metre canopy maps some larger cities have
derived from their own LiDAR flights. At 30 m a single cell can mix tree crown,
roof and road, so the study cannot resolve an individual street tree and must
work at the block or neighbourhood scale. Whether that resolution is fine enough
to separate canopy from impervious cover well enough to rank sites is a genuine
risk to the design, not a detail.

The satellite overpass hour is fixed and cannot be chosen. Landsat 8 crosses the
equator at about 10:12 a.m. local time, give or take five minutes, on a 16-day
repeat cycle. Every surface temperature the study uses is therefore a
mid-morning temperature. The study cannot observe the late-afternoon peak, and
cloud cover on overpass days further thins the usable summer scenes.

Finally, an ethical point that bears on how the results should be offered. The
study measures land-surface temperature — the radiometric temperature of roofs,
roads and tree crowns — and not the air temperature or thermal comfort that a
planting programme is actually judged on and that determines who suffers in a
heat wave. The two are related but not interchangeable, and the gap is widened
by the mid-morning overpass. A ranking built on surface temperature could send
trees to the blocks where roofs and asphalt are hottest at ten in the morning
rather than to the blocks where people are hottest at four in the afternoon. The
study must say so plainly wherever it reports a ranking, and must not let a
surface-temperature result stand in silently for a human-exposure claim.

## Prior work

Seven sources were found by live search and read for this brief. Each is listed
with a citation, a working link or DOI, and what it establishes for this study.

Jung, M. C., Dyson, K., and Alberti, M. (2021). Urban landscape heterogeneity
influences the relationship between tree canopy and land surface temperature.
*Urban Forestry & Urban Greening*, 57, 126930.
DOI: 10.1016/j.ufug.2020.126930 — Establishes, for Seattle and Baltimore on
30 m Landsat grid cells, that higher canopy cover goes with lower land-surface
temperature, that the size of the effect depends on development level and on how
much canopy is already present, and that the relationship is a nonlinear
threshold rather than a straight line. It also reports that how compact the
canopy is was not a significant predictor, which argues for measuring how much
canopy a block has rather than how it is arranged.

Elmes, A., Healy, M., Geron, N., Andrews, M. M., Rogan, J., Martin, D. G.,
Sangermano, F., Williams, C. A., and Weil, B. (2020). Mapping spatiotemporal
variability of the urban heat island across an urban gradient in Worcester,
Massachusetts using in-situ Thermochrons and Landsat-8 Thermal Infrared Sensor
(TIRS) data. *GIScience & Remote Sensing*, 57(7), 845–864.
DOI: 10.1080/15481603.2020.1818950 — Establishes in a mid-sized city, against
13 ground sensors and 30 Landsat images, that satellite surface temperature
tracks ground-level air temperature more consistently at sites with more than
47% canopy cover, and less consistently at sites with little canopy, eastern
solar exposure or nearby impervious surfaces. This is direct evidence that the
satellite-to-ground correspondence is itself uneven across the very gradient the
study wants to rank, and it is the closest opened source to the intended setting.

Ralls, C., Polyakov, A. Y., and Shandas, V. (2024). Scale-dependent effects of
urban canopy cover, canopy volume, and impervious surfaces on near-surface air
temperature in a mid-sized city. *Land*, 13(11), 1741.
DOI: 10.3390/land13111741 — Establishes, from car-mounted traverses in Portland,
Oregon, that canopy cover is associated with lower near-surface *air*
temperature, that the association is strongest at 60 m and 90 m radii rather
than at 10 m, and that impervious cover is the stronger term for morning and
night-time heat. It matters here for two reasons: it is the one opened source
that measures the air temperature a planting programme is judged on rather than
surface temperature, and its scale-dependence is a direct argument for analysing
at the block or neighbourhood scale instead of the individual cell.

US Geological Survey. Landsat Collection 2 Surface Temperature.
https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature —
Establishes that a ready-made surface temperature product in Kelvin exists for
Landsat 4 through 9, that it is intended for uses including urban heat island
work, and that there are no restrictions on its use under the agency's no-cost
open data policy. This is the study's temperature input and the reason the
four-month span is plausible.

US Geological Survey. Landsat 8. https://www.usgs.gov/landsat-missions/landsat-8
— Establishes the overpass constraint: an equatorial crossing at about
10:12 a.m. local time, a 16-day repeat cycle, and a thermal sensor whose native
resolution is 100 m rather than the 30 m of the optical bands. The crossing time
is the basis for treating every temperature in this study as a mid-morning value.

Multi-Resolution Land Characteristics Consortium. National Land Cover Database
data. https://www.mrlc.gov/data — Establishes that tree canopy cover is
published at 30 m as an annual series running from 1985 to 2025 for the
conterminous United States, derived from Landsat and Sentinel-2 imagery together
with US Forest Service inventory data. This is the study's canopy input, and its
30 m grid is what fixes the analysis to the block scale.

US Geological Survey. USGS EROS Archive — Land Cover — Annual NLCD Collection
1.2 Fractional Impervious Surface.
https://www.usgs.gov/centers/eros/science/usgs-eros-archive-land-cover-annual-nlcd-collection-12-fractional-impervious
— Establishes that the impervious layer gives the percent surface area of a 30 m
map pixel, processed to 30 m on an Albers Equal Area Conic projection, across
the forty-one years from 1985 to 2025. The consortium's data page lists this
layer beside the canopy layer but does not state its resolution, so this is the
page that supports treating canopy and impervious cover as measured at the same
cell size — the premise the four-month estimate rests on, and the reason the
confound between the two layers is a real risk rather than a mismatch of scales.

Four things these sources do not settle, and that the layout stage must
establish before the design can be trusted.

First, whether a canopy threshold for cooling transfers between cities. Jung and
colleagues report a nonlinear threshold in two large coastal cities and Elmes and
colleagues report a 47% figure for a different quantity in one mid-sized city;
no opened source gives a threshold that can be carried into a new city unexamined.

Second, whether 30 m canopy and impervious layers can be separated well enough at
the block scale to support a ranking without city-specific LiDAR. This is the
confound most likely to decide whether the study can answer its question, and
nothing opened here measures it.

Third, how mid-morning surface temperature relates to the late-afternoon air
temperature that matters for human exposure. Ralls and colleagues measure air
temperature and the remaining studies measure surface temperature, but no opened
source bridges the two for the same place and hour, so the size of the gap the
constraints describe is still unquantified.

Fourth, an operational definition of "mid-sized" and a defensible way to choose
which cities to study. The sources opened here work in Seattle, Baltimore,
Worcester and Portland without offering a population band or a sampling frame,
so the study must set and justify its own.
