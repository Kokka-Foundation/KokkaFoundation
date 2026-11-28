import { Link } from 'react-router-dom'
import Reveal from './Reveal'
import { halves, programs } from '../data/content'

/** The two halves of MAPS (our core principles) side by side. With `projects`, each lists the projects that
 *  carry it out. */
export default function MapsHalves({ projects = false }: { projects?: boolean }) {
  return (
    <div className="grid md:grid-cols-2 gap-12 lg:gap-20">
      {halves.map((h) => (
        <Reveal key={h.letter} className="border-t border-line/15 pt-8">
          <h3 className="text-3xl md:text-4xl font-serif font-normal text-ink-heading mb-4">{h.title}</h3>
          <p className="text-lg leading-relaxed">{h.body}</p>
          {projects && (
            <>
              <p className="text-ink-muted text-sm mt-8 mb-3">Projects</p>
              <ul className="space-y-2">
                {programs.filter((p) => p.maps.includes(h.letter)).map((p) => (
                  <li key={p.slug}>
                    <Link to={`/projects/${p.slug}`} className="text-ink-heading border-b border-line/20 transition-colors hover:border-ink-accent hover:text-ink-accent">
                      {p.title}
                    </Link>
                  </li>
                ))}
              </ul>
            </>
          )}
        </Reveal>
      ))}
    </div>
  )
}
