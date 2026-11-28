import type { ReactNode } from 'react'
import { Link } from 'react-router-dom'

/** The opening band of every page, always evergreen: the title and a short paragraph.
 *  Pages two levels deep pass `parent` and get a breadcrumb (Virgil C9). */
export default function PageHeader({ title, parent, children }: { title: ReactNode; parent?: { to: string; label: string }; children?: ReactNode }) {
  return (
    <header className="tone-dark pt-24 px-6 lg:px-8">
      <div className="max-w-7xl mx-auto py-20 lg:py-24">
        <div className="max-w-3xl">
          {parent && (
            <nav aria-label="Breadcrumb" className="text-sm mb-6">
              <Link to={parent.to} className="text-ink-accent underline underline-offset-4 decoration-ink-accent/40 transition-colors hover:decoration-ink-accent">{parent.label}</Link>
              <span className="text-ink-muted" aria-hidden="true"> / </span>
              <span className="text-ink-muted" aria-current="page">{typeof title === 'string' ? title : ''}</span>
            </nav>
          )}
          <h1 className="text-5xl md:text-6xl font-serif font-normal leading-tight text-ink-heading mb-6">{title}</h1>
          {children && <div className="text-lg leading-relaxed space-y-6">{children}</div>}
        </div>
      </div>
    </header>
  )
}
