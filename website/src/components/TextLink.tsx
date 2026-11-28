import { RiArrowRightLine } from '@remixicon/react'
import type { ReactNode } from 'react'
import { Link } from 'react-router-dom'

const CLASS = 'inline-flex items-center gap-2 text-sm font-semibold text-ink-accent border-b border-ink-accent/40 pb-1 transition-colors hover:border-ink-accent'

/** The site's one link style: underlined accent text with an arrow. `to` for a page on
 *  this site, `href` for anything else (a mailto, a giving page). */
export default function TextLink({ to, href, children }: { to?: string; href?: string; children: ReactNode }) {
  const inner = <>{children}<RiArrowRightLine size={16} aria-hidden="true" /></>
  return href
    ? <a href={href} className={CLASS} rel={href.startsWith('http') ? 'noopener' : undefined}>{inner}</a>
    : <Link to={to ?? '/'} className={CLASS}>{inner}</Link>
}
