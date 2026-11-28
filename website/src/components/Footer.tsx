import DesignCredit from './DesignCredit'
import { Link } from 'react-router-dom'
import Logo from './Logo'
import { CONTACT_EMAIL, MAPS, STATUS_NOTE, programs } from '../data/content'

export default function Footer() {
  return (
    <footer className="tone-deep border-t border-line/10">
      <div className="max-w-7xl mx-auto px-6 lg:px-8 py-16">
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-10 mb-12">
          <div className="md:col-span-2 lg:col-span-1">
            <div className="mb-5"><Logo small playOnView /></div>
            <p className="text-sm leading-relaxed">
              <span className="text-ink-accent font-semibold">{MAPS.acronym}:</span> {MAPS.words.join(' ')}
            </p>
          </div>

          <div>
            <h2 className="text-xs font-semibold mb-4 uppercase tracking-widest text-ink-accent">Projects</h2>
            <ul className="space-y-2.5 text-sm">
              {programs.map((p) => (
                <li key={p.slug}>
                  <Link to={`/projects/${p.slug}`} className="transition-colors hover:text-ink-heading">{p.title}</Link>
                </li>
              ))}
            </ul>
          </div>

          <div>
            <h2 className="text-xs font-semibold mb-4 uppercase tracking-widest text-ink-accent">The Foundation</h2>
            <ul className="space-y-2.5 text-sm">
              <li><Link to="/about" className="transition-colors hover:text-ink-heading">About and governance</Link></li>
              <li><Link to="/mission" className="transition-colors hover:text-ink-heading">Mission</Link></li>
              <li><Link to="/projects" className="transition-colors hover:text-ink-heading">All projects</Link></li>
              <li><Link to="/get-involved" className="transition-colors hover:text-ink-heading">Get involved</Link></li>
            </ul>
          </div>

          <div>
            <h2 className="text-xs font-semibold mb-4 uppercase tracking-widest text-ink-accent">Write to us</h2>
            <a href={`mailto:${CONTACT_EMAIL}`} className="text-sm transition-colors hover:text-ink-heading break-all">{CONTACT_EMAIL}</a>
            <p className="text-sm mt-3">Pittsburgh, Pennsylvania</p>
          </div>
        </div>

        <div className="pt-8 border-t border-line/10 space-y-3 text-xs text-ink-muted leading-relaxed">
          <p className="max-w-3xl">{STATUS_NOTE}</p>
          <p>This site sets no cookies and uses no tracking or analytics. <Link to="/legal" className="underline underline-offset-4 transition-colors hover:text-ink-heading">Legal</Link></p>
          {/* Matches the client sites: copyright, then the credit beneath it, at 15px. */}
          <div className="pt-4 space-y-2 text-[15px] leading-relaxed text-ink-body">
            <p>© {new Date().getFullYear()} Kokka Foundation.</p>
            <DesignCredit />
          </div>
        </div>
      </div>
    </footer>
  )
}
