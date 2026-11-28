import type { CSSProperties } from 'react'
import logo from '../assets/grg-lockup-line.svg?url'

/** The design credit every Ganges River Group client site carries beside its copyright
 *  line, ported word for word from kokkaco-sites platform/packages/theme DesignCredit.astro:
 *  "Website Designed by [GRG line lockup], a DBA of Kokka & Company". The lockup is drawn
 *  as a CSS mask filled with currentColor, so it takes the footer's ink and never brings
 *  GRG colours into this palette. Styles are in index.css under .grg-credit.
 *  `measure`: width of ", a DBA of Kokka & Company" in this font, in em, plus room. */
export default function DesignCredit({ measure = 14.2, className = '' }: { measure?: number; className?: string }) {
  return (
    <p className={`grg-credit ${className}`} style={{ '--grg-credit-measure': measure } as CSSProperties}>
      <span className="grg-credit__unit">Website Designed by</span>{' '}
      <span className="grg-credit__by">
        <span className="grg-credit__unit">
          <a
            className="grg-credit__logo"
            href="https://gangesrivergroup.com"
            rel="noopener"
            aria-label="Ganges River Group"
            style={{ '--grg-logo': `url("${logo}")` } as CSSProperties}
          >
            <span aria-hidden="true" />
          </a>
          , a DBA of
        </span>{' '}
        <span className="grg-credit__unit">Kokka &amp; Company</span>
      </span>
    </p>
  )
}
