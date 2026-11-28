// All site copy lives here. Each block names its source:
//   [bylaws]    legal/bylaws.md
//   [strategy]  strat/strategy.md
//   [framework] legal/partnership_framework.md
//   [MAPS]      the Foundation's mantra, as written on kokkaco.com
//   [DRAFT]     written for the site, not in a Foundation document: approve or replace
// When the Board adopts or changes a source document, update the matching block.

export const CONTACT_EMAIL = 'support@kokkafoundation.org'

// [DRAFT] The online giving page (Stripe, Givebutter, PayPal Giving Fund...), once one is
// set up. Until then, the Donate links open an email to CONTACT_EMAIL.
export const DONATE_URL: string | null = null

// The home page hero film: real footage we own or are licensed to use. No AI-generated
// people standing in for the community (Virgil, Law 4), and no stock clips of identifiable
// people: free stock sites give no model releases, and strangers would read as people we serve.
// Files go in public/media/: an H.264 MP4 (yuv420p, 1280 wide, no audio, under ~5 MB) and
// a JPEG poster frame. Footage we film ourselves needs no credit; licensed footage gets one,
// which the Legal page lists (not the home page).
//
// [DRAFT] TEMPORARY STOCK FOOTAGE, chosen by the founder on 18 November 2026 until we film
// our own. Four clips cut into one 34 s film with 1 s crossfades and a short dip to evergreen
// at the loop point, in this order:
//   1-3. Pixabay 216968 (rivers and bridges), 217223 (Downtown, Port Authority buses),
//        216971 (Station Square) by Richard_Gapinski. Pixabay Content License: free use,
//        modification allowed, attribution optional.
//   4.   Pexels 32635747 (aerial at dusk) by Aki HP, played forwards then backwards.
//        Pexels License: free commercial use, attribution optional.
// None show identifiable people.
export type MediaCredit = { author: string; source: string; url: string; license: string; clips: string }
export const HERO_VIDEO: { src: string; poster: string; credits: MediaCredit[] } | null = {
  src: '/media/pittsburgh.mp4',
  poster: '/media/pittsburgh.jpg',
  credits: [
    {
      author: 'Richard_Gapinski',
      source: 'Pixabay',
      url: 'https://pixabay.com/users/richard_gapinski-44321207/',
      license: 'the Pixabay Content License',
      clips: 'the rivers and bridges, Downtown, and Station Square',
    },
    {
      author: 'Aki HP',
      source: 'Pexels',
      url: 'https://www.pexels.com/video/aerial-drone-view-of-pittsburgh-skyline-at-dusk-32635747/',
      license: 'the Pexels License',
      clips: 'the city at dusk',
    },
  ],
}

export type Letter = 'M' | 'A'

// [MAPS]
export const MAPS = {
  acronym: 'MAPS',
  words: ['Modernization', 'and', 'Accountability', 'for', 'Public', 'Services'],
  mantra:
    'Public services should run on modern tools, and they should answer to the people who rely on them.',
}

// What each half of MAPS means in practice. [DRAFT] condensed from [bylaws] §2.1
// (civic technology, digital services, technical capacity-building) and [strategy] §0
// (publish the data, the methods and the sources).
export const halves: { letter: Letter; title: string; body: string }[] = [
  {
    letter: 'M',
    title: 'Modernization',
    body: 'Building civic technology and digital services for the public agencies and community groups that serve under resourced neighborhoods, and training local students to build it with us.',
  },
  {
    letter: 'A',
    title: 'Accountability',
    body: 'Measuring, testing and publishing what we find about public services and the things people rely on, with the data, the methods and the sources attached, so anyone can check the work.',
  },
]

// [DRAFT] condensed from [bylaws] §2.1 and [MAPS]. Approve or replace.
export const MISSION_STATEMENT =
  'Modern tools for the public services Pittsburgh’s communities depend on, and public proof of how well those services work.'

// [bylaws] §2.1
export const WHO_WE_SERVE =
  'Under resourced communities in the Pittsburgh region, and the public agencies and community organizations that serve them.'

// [bylaws] status, as described in README.md
export const STATUS_NOTE =
  'Kokka Foundation is a Pennsylvania nonprofit corporation being organized under Section 501(c)(3) of the Internal Revenue Code. We have not yet received an IRS determination, so we can’t yet confirm that gifts are tax deductible.'

export type Program = {
  slug: string
  number: string
  title: string
  place: string
  maps: Letter[]
  summary: string
  problem: string
  work: string[]
}

// [strategy] §2. The first three projects, in the order the Foundation plans to start them.
// None is running yet (22 November 2026).
export const programs: Program[] = [
  {
    slug: 'kokka-lab',
    number: '01',
    title: 'The Kokka Lab',
    place: 'Independent research',
    maps: ['A'],
    summary:
      'Independent research into the things people rely on, published in full so anyone can check it.',
    problem:
      'People are asked to trust claims about their health, their environment and their public services without seeing the evidence. Much of the research that exists is paid for by the people it studies.',
    work: [
      'Independent studies on questions that matter to the public, chosen for their impact rather than their funding.',
      'Every dataset, method and source published, including results that don’t support what we expected.',
      'No funding from anyone we study.',
    ],
  },
  {
    slug: 'education',
    number: '02',
    title: 'Education',
    place: 'The Pittsburgh region',
    maps: ['M'],
    summary:
      'Opening paths into good careers for people the system has overlooked.',
    problem:
      'Talented students and adults in under resourced communities often have no clear route into skilled, well paid work, even when employers nearby can’t fill those jobs.',
    work: [
      'Hands on learning in technology, science and the skilled trades.',
      'Partnerships with employers, unions and schools, so learning leads to real jobs.',
      'Paid, real work on the Foundation’s own projects where possible.',
      'Support for families and adult learners, not just students.',
    ],
  },
  {
    slug: 'public-data',
    number: '03',
    title: 'Public Government Data Synchronization and Visibility',
    place: 'Pittsburgh and Allegheny County',
    maps: ['M', 'A'],
    summary:
      'Helping government run on modern, connected data, and letting the public see it.',
    problem:
      'Public records sit in separate systems that don’t talk to each other. Staff do the same work twice, and residents can’t easily see how services and public money perform.',
    work: [
      'Modern tools that help agencies share data and keep it in sync.',
      'Open, searchable public records, with every source linked.',
      'Regular updates, so the public picture stays current.',
      'Nonpartisan, always.',
    ],
  },
  {
    slug: 'government-affairs',
    number: '04',
    title: 'Government Affairs',
    place: 'Pennsylvania',
    maps: ['A'],
    summary:
      'Bringing independent evidence into public decisions, and helping residents take part in them.',
    problem:
      'Decisions about public services are often made without independent evidence, and residents rarely get a clear view of what their governments are considering or how to take part.',
    work: [
      'Nonpartisan briefs built on our research and data.',
      'Working with officials of every party, and testifying when invited.',
      'Helping residents understand and take part in public decisions.',
      'Never endorsing candidates, and keeping lobbying within the limits for charities.',
    ],
  },
  {
    slug: 'health-care',
    number: '05',
    title: 'Health Care',
    place: 'The Pittsburgh region',
    maps: ['M'],
    summary:
      'Making good health care reachable for people who can’t afford it or can’t get to it.',
    problem:
      'Cost, distance and long waits keep many people from the care they need, so problems that could be caught early are found late, when they are harder and more expensive to treat.',
    work: [
      'Free or low cost care, funded by the communities it serves.',
      'Partnerships with hospitals, clinics and health professionals, rather than starting from scratch.',
      'Tools that make it easier to find care, understand costs and get seen sooner.',
      'Public reporting on who is served and what it achieves.',
    ],
  },
]

// [strategy] §0, §2 (Pillar B "partner, don't duplicate"), §5 independence policy
export const principles = [
  {
    title: 'Start here',
    body: 'Pittsburgh first. A few things people can see and measure, done well, before we take them anywhere else in the country.',
  },
  {
    title: 'Publish everything',
    body: 'The data, the methods and the sources, so anyone can check our work. That includes the results that don’t support our hunches.',
  },
  {
    title: 'Partner, don’t duplicate',
    body: 'Agencies and community groups are already doing much of this work. We’ll build tools for them and fill gaps, rather than starting over.',
  },
  {
    title: 'Stay independent',
    body: 'No money from companies we study. Nonpartisan, always.',
  },
]

// [strategy] §1 guardrails
export const clearLines = [
  'We never endorse or oppose a candidate for public office, or tell anyone how to vote.',
  'We don’t take money from companies we are studying.',
  'We don’t publish a claim we can’t source.',
]

// Conflict of Interest Policy (adopted 27 November 2026) §§4, 7. Only what an adopted document covers.
export const governance = [
  {
    title: 'Conflicts out in the open',
    body: 'A director with a conflict discloses it, leaves the room and doesn’t vote. Each decision is recorded in the minutes with the reasoning behind it.',
  },
]

// [strategy] Pillar D research tracks D1–D6
export const researchTracks = [
  { title: 'Bottled water and microplastics', body: 'What is in popular bottled waters compared with Pittsburgh tap water, and do heat and shelf time change it?' },
  { title: 'Plastic pollution', body: 'Which brands make up the plastic in our rivers and on our streets?' },
  { title: 'Emissions: personal and industrial', body: 'How much of the region’s emissions come from individual choices, and how much from a small number of large facilities?' },
  { title: 'What we eat', body: 'What does the evidence actually say about ultra processed food, cooking oils and new meat alternatives, and who funded each study?' },
  { title: 'Petrochemicals in healthcare', body: 'Where are patients exposed to plastics and plasticizers in medical care, and who funds medical research and education?' },
  { title: 'Private equity and essential services', body: 'Who owns the region’s hospitals, nursing homes and essential services, and what happened to price, staffing and quality after they changed hands?' },
]

// [strategy] §4 Q1, Pillars B and D, §5 funding. Subject lines are [DRAFT].
export const ways: { title: string; body: string; subject: string; donate?: boolean }[] = [
  { title: 'Get support for your organization', body: 'Public agencies, schools, unions, river groups and community organizations: tell us what you’re working on, and we’ll see how we can help, whether that’s a tool, a dataset or a pair of hands.', subject: 'Support for our organization' },
  { title: 'Volunteer', body: 'Tell us you’d like to help with Kokka Lab sampling days or mentoring students, and we’ll be in touch when they start.', subject: 'Volunteering' },
  { title: 'Review our research', body: 'University scientists willing to review a Kokka Lab study before it is released.', subject: 'Research review' },
  { title: 'Donate', body: 'Gifts help us get this work started. We never take money from companies we study.', subject: 'Donation', donate: true },
]
