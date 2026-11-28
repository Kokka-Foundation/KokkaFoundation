import type { ReactNode } from 'react'

export type Tone = 'dark' | 'paper'

/** A full-width band. Pages alternate dark (evergreen) and paper (off-white). */
export default function Section({ tone, children, id }: { tone: Tone; children: ReactNode; id?: string }) {
  return (
    <section id={id} className={`tone-${tone} py-20 px-6 lg:px-8`}>
      <div className="max-w-7xl mx-auto">{children}</div>
    </section>
  )
}
