# Checking the brief's sources against the pages

Checked 2026-11-01. This file, like the rest of the project, is public.

Every source cited in the research brief was opened again and read against what
the page actually says, rather than against recollection. Both a web search tool
and a page-fetching tool were available and working in this session, and both
were used; where a publisher refused automated access, the route taken instead
is named in the entry. The brief carried six sources when this check began and
carries seven now: reading the consortium's data page showed that it does not
support one claim the brief rested on it, and the page that does support that
claim has been added.

A note on method that applies throughout. Three of the seven sources are journal
articles behind publishers that return HTTP 403 to an automated fetch —
Elsevier, Taylor & Francis and MDPI all refused. For those, the bibliographic
details were confirmed from the Crossref record, which is the registration
record the publisher itself deposits for the DOI and is therefore the
authoritative statement of title, authors, journal, year, volume, issue and
pages. The substantive claims the brief attributes to each article were
confirmed from the article's own abstract as deposited with indexing services
(Semantic Scholar for all three, and the Directory of Open Access Journals for
the two that are indexed there). Every quoted phrase below comes from the
article's own abstract text, not from a secondary description of it. The three
agency pages were fetched and read directly.

## Jung, Dyson and Alberti (2021), *Urban Forestry & Urban Greening*

Resolved DOI 10.1016/j.ufug.2020.126930. The DOI resolves, redirecting to
Elsevier, which refused the fetch; the Crossref record for the DOI and the
deposited abstract were read instead.

The record gives the title as "Urban Landscape Heterogeneity Influences the
Relationship between Tree Canopy and Land Surface Temperature", the authors in
the order Meen Chel Jung, Karen Dyson, Marina Alberti, the journal as *Urban
Forestry & Urban Greening*, the year as 2021, the volume as 57 and the article
number as 126930. No issue number is assigned. The abstract describes two
coastal cities, Seattle and Baltimore, analysed on 30 m Landsat grid cells with
land cover subdivided by canopy share; it reports that temperature rises with
development intensity and falls with canopy cover, that the cooling effect
depends on development level and on existing cover, that the effect follows a
nonlinear threshold relationship rather than a straight line, and that
compactness of canopy cover was not significant.

Matched. Every citation detail and every claim the brief draws from this paper
is the paper's own. The brief renders the title in sentence case, as it does for
all three articles; the words are the published words.

## Elmes and colleagues (2020), *GIScience & Remote Sensing*

Resolved DOI 10.1080/15481603.2020.1818950. The DOI resolves, redirecting to
Taylor & Francis, which refused the fetch; the Crossref record and the deposited
abstract were read instead, and the abstract was cross-read in the Directory of
Open Access Journals listing for the same article.

The record gives the title as "Mapping spatiotemporal variability of the urban
heat island across an urban gradient in Worcester, Massachusetts using in-situ
Thermochrons and Landsat-8 Thermal Infrared Sensor (TIRS) data", the authors in
the order A. Elmes, M. Healy, N. Geron, M. M. Andrews, J. Rogan, D. G. Martin,
F. Sangermano, C. A. Williams, B. Weil, the journal as *GIScience & Remote
Sensing*, the year as 2020, volume 57, issue 7, pages 845–864.

On the 47% figure, which the brief had reason to doubt: it is the paper's own
number, and it describes the quantity the brief says it describes. The abstract
opens "Landsat-8 derived Land Surface Temperature (LST) is used to measure
Surface Urban Heat Island (SUHI) patterns" and reports that sites with over 47%
canopy cover showed more consistent agreement between the satellite and in-situ
readings, together with less temperature variability. It also reports that sites
with more eastern solar exposure, less tree canopy or more nearby impervious
surfaces ran warmer and diverged further from the satellite values. The study
logged near-surface air temperature at 13 sites with iButton Thermochron sensors
between 13 June 2013 and 28 October 2014, and compared those readings against
30 Landsat-8 TIRS images from the same period.

Matched, with one correction made to the brief. The sensor count, the image
count, the 47% threshold and what it governs are all confirmed. The brief
described the Thermochron readings as "ground-level temperature"; the sensors
record near-surface air temperature, and since the brief elsewhere rests a great
deal on the distinction between surface and air temperature, that looseness was
worth closing. The sentence now reads "ground-level air temperature".

## Ralls, Polyakov and Shandas (2024), *Land*

Resolved DOI 10.3390/land13111741. The DOI resolves, redirecting to MDPI, which
refused both the article page and its open-access PDF; the Crossref record and
the deposited abstract were read instead.

The record gives the title as "Scale-Dependent Effects of Urban Canopy Cover,
Canopy Volume, and Impervious Surfaces on Near-Surface Air Temperature in a
Mid-Sized City", the authors in the order Carson Ralls, Anne Y. Polyakov, Vivek
Shandas, the journal as *Land*, the year as 2024, volume 13, issue 11, article
number 1741. The abstract places the study in Portland, Oregon, using a
car-mounted sensor sampled in the morning, afternoon and evening. It states that
near-surface air temperature "increased linearly with impervious surface cover
and decreased linearly with tree canopy cover", names the four analysis radii as
"(10, 30, 60, 90 m radii)", reports the canopy effect growing with scale "with
60 and 90 m scales having the greatest measurable effect", and concludes that
"reducing impervious surface cover remains critical for reducing morning and
presumed nighttime urban heat".

Matched. The brief's statement that the association is strongest at 60 m and
90 m rather than at 10 m is the paper's own finding, and 10 m is genuinely one
of the radii tested, so the comparison the brief draws is a fair one.

## US Geological Survey, Landsat Collection 2 Surface Temperature

Fetched directly. The page resolves and supports the claim the brief makes of
it. It states that the product "measures the Earth's surface temperature in
Kelvin", gives the scaling by which the stored value is converted, and lists
availability for Landsat 9 OLI-2, Landsat 8 OLI, Landsat 7 ETM+ and Landsat 4
and 5 TM — the span the agency itself writes as "Landsat 4-9". It names urban
heat island effects among the intended applications. On licensing it states
plainly that "There are no restrictions on the use of Landsat products", with
image credit optional, and refers to the no-cost open data policy that has
"remain[ed] intact since its inception in 2008".

Matched. The Kelvin product, the mission span and the open licence are all on
the page.

## US Geological Survey, Landsat 8

Fetched directly, and the orbit sentence was read a second time and transcribed
word for word, because the crossing time is the sole basis for treating every
temperature in this study as a mid-morning value and because a different figure
circulates widely enough to be worth ruling out.

The page's Orbit Facts section reads, verbatim: "Orbits the Earth in a
sun-synchronous, near-polar orbit (98.2 degrees inclination)"; "Has a 16-day
repeat cycle with an equatorial crossing time of 10:12 a.m.  +/- 5 minutes";
"8-day offset with Landsat 9". On resolution the band table lists "Band 10 TIRS
1 (10.6 - 11.19 µm) 100 m" and "Band 11 TIRS 2 (11.5 - 12.51 µm) 100 m" against
30 m for the reflective bands such as "Band 4 Red (0.64 - 0.67 µm) 30 m" and
15 m for the panchromatic band.

Matched. The 10:12 a.m. crossing with a five-minute tolerance, the 16-day repeat
and the 100 m native thermal resolution are the page's own figures, and the
brief's careful wording about *native* thermal resolution is the right one,
since the delivered product is resampled.

Worth recording for anyone who meets a different number, because two others are
in circulation and both have real provenance. NASA's Landsat 8 mission page
agrees with the US Geological Survey, giving "Equatorial Crossing Time: Nominally
10:12 AM (± 5 min.) local time (descending node)". The USGS Landsat 8 Data Users
Handbook (LSDS-1574) states a crossing "at 10:11 a.m. (+/−15 min) Mean Local Time
(MLT) during the descending node", and the European Space Agency's mission
overview gives a descending equator crossing at 10:00 local time. The brief
follows the mission page it cites, and that page is corroborated by NASA, so the
figure in the brief is the right one to use. Why the three differ is not
something these pages state and this check does not claim to explain it; what
can be said is that 10:00 reads as a round design value, the handbook's wider
tolerance accompanies a mean-local-time statement, and the two mission pages
agree on the operational figure. Nothing in the brief needed changing.

## Multi-Resolution Land Characteristics Consortium, National Land Cover Database data

Fetched directly, and read twice with different questions because the end year
of the canopy series was the detail the brief had most reason to doubt.

The page headlines "National Annual Tree Canopy Cover data now available from
1985-2025", published 13 October 2026, and the body states that "Annual data for
the contiguous United States is now available from 1985-2025". It gives the
spatial resolution as 30 metres, names Landsat and Sentinel-2 imagery as the
source together with USDA Forest Service Forest Inventory and Analysis data, and
credits the Forest Service Geospatial Office and the Forest Inventory and
Analysis group with building and maintaining the dataset. The headline also
extends coverage to Southeastern Alaska, Hawaii, Puerto Rico and the US Virgin
Islands, so the brief's narrower claim for the conterminous United States is
accurate and conservative.

Matched, and the doubt about the end year resolves in the brief's favour: 2025
is right. The same page lists the companion "Fractional Impervious Surface" and
"Impervious Descriptor" products in the Annual NLCD Collection 1.2 suite
covering 1985 to 2025, but does not itself state their resolution. That gap is
what prompted opening the seventh source below.

## US Geological Survey, Annual NLCD Collection 1.2 Fractional Impervious Surface

Fetched directly. This page was opened because the consortium's data page names
the impervious layer without giving its resolution, while the brief rests its
feasibility argument on canopy, impervious cover and surface temperature being
measured at the same cell size.

The page describes the product as giving "the fractional or percent surface area
of a 30-meter map pixel" and states that the products are "processed to
30-meter resolution on an Albers Equal Area Conic (AEA) projection", with the
span given in the download example as "Years = 1985 to 2025 (41 years)" and the
collection described as "41 years of CU land cover dynamics".

Matched, and the brief has been changed in two ways as a result. This page is
now cited in the brief's own list of prior work, so a reader can verify the
common-cell-size premise without leaving the brief; the stated count of sources
moved from six to seven accordingly. And the brief's claim that the three
products sit "on a common 30 m grid" has been made exact: they share a 30 m cell
size, but the national land cover layers are distributed on an Albers Equal Area
Conic projection, so a common grid is something the study must construct by
reprojection rather than something it inherits. That is routine work and does
not threaten the four-month estimate, but the brief should not have implied the
grids already agree.

## Where this leaves the brief

Every source was confirmed against the page itself. None had to be removed, and
one was added. The two details flagged in advance both came back in the brief's
favour: the canopy series does run to 2025, and the 47% figure is the Worcester
paper's own number for the quantity the brief attributes to it. A third detail,
not flagged in advance but load-bearing, was re-read and transcribed word for
word — the 10:12 a.m. equatorial crossing — and it too stands, with the
competing figures and their sources recorded so that meeting one elsewhere does
not reopen a settled question.

Three changes were made to the brief. The description of what the Worcester
study's sensors measure now says near-surface air temperature rather than
ground-level temperature. The claim that the three products share a common 30 m
grid now says they share a 30 m cell size and that the study must put them on a
common grid, which is what the projections actually allow. And the US Geological
Survey EROS page for the impervious layer has been added to the brief's list of
prior work, so the premise behind the four-month estimate can be checked from
the brief itself.

The one honest limitation is that three publisher pages refused automated
access, so for those articles the confirmation rests on the Crossref
registration record and on the abstracts the publishers deposited with indexing
services, rather than on the typeset article. That is sufficient for every
citation detail and for every claim the brief makes, all of which live in the
title, the author list, the bibliographic record or the abstract. It would not
be sufficient for a claim drawn from a paper's results tables, and the brief
makes none.
