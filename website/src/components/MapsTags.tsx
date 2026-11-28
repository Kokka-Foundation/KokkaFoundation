import { halves, type Letter } from '../data/content'

/** Which half of MAPS a project serves, as small labels. */
export default function MapsTags({ letters }: { letters: Letter[] }) {
  return (
    <span className="inline-flex flex-wrap gap-2">
      {letters.map((l) => (
        <span key={l} className="px-2.5 py-1 rounded border border-ink-accent/40 text-ink-accent text-xs font-semibold">
          {halves.find((h) => h.letter === l)!.title}
        </span>
      ))}
    </span>
  )
}
