import { RiArrowRightLine } from '@remixicon/react'
import type { ReactNode } from 'react'
import { Link } from 'react-router-dom'

export type Row = { label?: ReactNode; title?: string; body?: ReactNode; to?: string; href?: string }

/** The one list pattern: ruled rows with a small accent label, a serif title and a line
 *  of text. A row with `to` (internal) or `href` (mailto, external) is a link. */
export default function Rows({ rows }: { rows: Row[] }) {
  return (
    <ol className="divide-y divide-line/15 border-y border-line/15">
      {rows.map((r, i) => {
        const inner = (
          <>
            {r.label && <span className="text-ink-accent text-sm font-semibold tabular-nums pt-1.5">{r.label}</span>}
            <span>
              {r.title && <span className="block text-2xl font-serif text-ink-heading mb-2 transition-colors group-hover:text-ink-accent">{r.title}</span>}
              {r.body && <span className="block leading-relaxed">{r.body}</span>}
            </span>
            {(r.to || r.href) && <RiArrowRightLine size={20} className="text-ink-accent mt-1.5 hidden md:block" aria-hidden="true" />}
          </>
        )
        const grid = `grid gap-2 md:gap-6 py-7 ${r.label ? 'md:grid-cols-[10rem_1fr_auto]' : 'md:grid-cols-[1fr_auto]'}`
        return (
          <li key={i}>
            {r.to ? <Link to={r.to} className={`group ${grid}`}>{inner}</Link>
              : r.href ? <a href={r.href} className={`group ${grid}`}>{inner}</a>
              : <div className={grid}>{inner}</div>}
          </li>
        )
      })}
    </ol>
  )
}
