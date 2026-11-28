import { useEffect } from 'react'
import { Navigate, Route, Routes, useLocation, useParams } from 'react-router-dom'
import Footer from './components/Footer'
import Navigation from './components/Navigation'
import { MAPS, programs } from './data/content'
import AboutPage from './pages/AboutPage'
import GetInvolvedPage from './pages/GetInvolvedPage'
import HomePage from './pages/HomePage'
import LegalPage from './pages/LegalPage'
import MissionPage from './pages/MissionPage'
import NotFoundPage from './pages/NotFoundPage'
import ProjectPage from './pages/ProjectPage'
import ProjectsPage from './pages/ProjectsPage'

const TITLES: Record<string, string> = {
  '/about': 'About',
  '/mission': 'Mission',
  '/projects': 'Projects',
  '/get-involved': 'Get Involved',
  '/legal': 'Legal',
  ...Object.fromEntries(programs.map((p) => [`/projects/${p.slug}`, p.title])),
}

/** Every URL that is prerendered to static HTML at build time (scripts/prerender.mjs). */
export const PAGES = ['/', ...Object.keys(TITLES)]

// One description per page (Virgil A3), under about 160 characters.
const DESCRIPTIONS: Record<string, string> = {
  '/': `${MAPS.words.join(' ')}. A Pittsburgh nonprofit building public tools and research for under resourced communities.`,
  '/mission': `MAPS: ${MAPS.mantra}`,
  '/projects': 'Our first projects in Pittsburgh: the Kokka Lab, education, public government data, government affairs and health care.',
  '/about': 'Who runs Kokka Foundation, how it is governed, and how it relates to Kokka & Company.',
  '/get-involved': 'See how we can help support your organization, volunteer, review our research or donate.',
  '/legal': 'Privacy, cookies, copyright and accessibility for the Kokka Foundation website.',
  ...Object.fromEntries(programs.map((p) => [`/projects/${p.slug}`, p.summary])),
}

/** Old /focus-areas/:slug and /ideas/:slug links (the section is Projects again, 22 November 2026). Retired
 *  slugs go to their successor project, or to the list. */
const RENAMED: Record<string, string> = { research: 'kokka-lab', pathways: 'education', 'public-money': 'public-data' }
function OldProjectLink() {
  const { slug = '' } = useParams()
  const target = RENAMED[slug] ?? slug
  return <Navigate to={programs.some((p) => p.slug === target) ? `/projects/${target}` : '/projects'} replace />
}

export function descriptionFor(path: string) {
  return DESCRIPTIONS[path] ?? DESCRIPTIONS['/']
}

export function titleFor(path: string) {
  return TITLES[path] ? `${TITLES[path]} · Kokka Foundation` : 'Kokka Foundation'
}

function RouteEffects() {
  const { pathname, hash } = useLocation()
  useEffect(() => {
    document.title = titleFor(pathname)
    if (hash) {
      requestAnimationFrame(() => document.getElementById(hash.slice(1))?.scrollIntoView({ behavior: 'smooth' }))
      return
    }
    window.scrollTo(0, 0)
  }, [pathname, hash])
  return null
}

/** The whole site, without a router; main.tsx and entry-server.tsx supply one. */
export default function App() {
  return (
    <>
      <RouteEffects />
      <a href="#main" className="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:left-2 focus:z-[60] focus:bg-[#86DB9D] focus:text-[#1B3320] focus:px-4 focus:py-2 focus:rounded">
        Skip to content
      </a>
      <Navigation />
      <main id="main">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/mission" element={<MissionPage />} />
          <Route path="/projects" element={<ProjectsPage />} />
          <Route path="/projects/:slug" element={<ProjectPage />} />
          <Route path="/focus-areas" element={<Navigate to="/projects" replace />} />
          <Route path="/focus-areas/:slug" element={<OldProjectLink />} />
          <Route path="/ideas" element={<Navigate to="/projects" replace />} />
          <Route path="/ideas/:slug" element={<OldProjectLink />} />
          <Route path="/about" element={<AboutPage />} />
          <Route path="/get-involved" element={<GetInvolvedPage />} />
          <Route path="/legal" element={<LegalPage />} />
          <Route path="/work" element={<Navigate to="/projects" replace />} />
          <Route path="/research" element={<Navigate to="/projects/kokka-lab" replace />} />
          <Route path="*" element={<NotFoundPage />} />
        </Routes>
      </main>
      <Footer />
    </>
  )
}
