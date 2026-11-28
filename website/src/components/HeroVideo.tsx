import { RiPauseLine, RiPlayLine } from '@remixicon/react'
import { useEffect, useRef, useState } from 'react'

/** A muted, looping background film behind the home page hero.
 *  It plays only after hydration and never when the visitor prefers reduced motion,
 *  in which case the poster frame shows. A pause button satisfies WCAG 2.2.2. */
export default function HeroVideo({ src, poster }: { src: string; poster: string }) {
  const ref = useRef<HTMLVideoElement>(null)
  const [playing, setPlaying] = useState(false)

  useEffect(() => {
    const v = ref.current
    if (!v || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
    v.play().then(() => setPlaying(true)).catch(() => setPlaying(false))
  }, [])

  const toggle = () => {
    const v = ref.current
    if (!v) return
    if (v.paused) v.play().then(() => setPlaying(true)).catch(() => {})
    else { v.pause(); setPlaying(false) }
  }

  return (
    <>
      <video
        ref={ref}
        className="absolute inset-0 w-full h-full object-cover"
        poster={poster}
        muted
        loop
        playsInline
        preload="metadata"
        aria-hidden="true"
        tabIndex={-1}
      >
        <source src={src} type="video/mp4" />
      </video>
      {/* Scrim: keeps the white type legible over any frame. */}
      {/* A flat tint plus one gradient (Virgil B5), darkest at the bottom left where the type sits. */}
      <div className="absolute inset-0 bg-[#0A1A10]/60 md:bg-[#0A1A10]/45" aria-hidden="true" />
      <div className="absolute inset-0 bg-gradient-to-tr from-[#0A1A10]/85 via-[#0A1A10]/40 to-transparent" aria-hidden="true" />
      <div className="absolute bottom-0 inset-x-0 px-6 lg:px-8 pb-6">
        <div className="max-w-7xl mx-auto flex justify-end text-sm">
          <button
            type="button"
            onClick={toggle}
            className="inline-flex items-center gap-2 text-ink-body transition-colors hover:text-ink-heading"
            aria-label={playing ? 'Pause the background film' : 'Play the background film'}
          >
            {playing ? <RiPauseLine size={18} aria-hidden="true" /> : <RiPlayLine size={18} aria-hidden="true" />}
            {playing ? 'Pause' : 'Play'}
          </button>
        </div>
      </div>
    </>
  )
}
