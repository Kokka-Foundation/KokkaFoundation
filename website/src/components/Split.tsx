import type { ReactNode } from 'react'
import Reveal from './Reveal'

/** The standard section layout: the heading and a short intro on the left, the content
 *  on the right. One heading per section, no label above it (Virgil B25). */
export default function Split({ title, intro, children }: { title: string; intro?: ReactNode; children?: ReactNode }) {
  return (
    <div className="grid lg:grid-cols-3 gap-12">
      <div>
        <h2 className="text-4xl md:text-5xl font-serif font-normal leading-tight text-ink-heading">{title}</h2>
        {intro && <div className="mt-6 leading-relaxed space-y-6">{intro}</div>}
      </div>
      {children && <Reveal className="lg:col-span-2">{children}</Reveal>}
    </div>
  )
}
