import { useEffect, useRef } from 'react'
import { Link } from 'react-router-dom'
import lockup from '../assets/lockup-horizontal-reverse.svg'

/** The smiling K (mint colourway) fades in and the wordmark slides out; hover tucks it
 *  back. With playOnView, the intro waits until the logo scrolls into view. */
export default function Logo({ small = false, playOnView = false }: { small?: boolean; playOnView?: boolean }) {
  const ref = useRef<HTMLAnchorElement>(null)

  useEffect(() => {
    const el = ref.current
    if (!playOnView || !el) return
    const io = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) { el.classList.remove('logo-fx-waiting'); io.disconnect() }
    }, { threshold: 0.6 })
    io.observe(el)
    return () => io.disconnect()
  }, [playOnView])

  return (
    <Link
      ref={ref}
      to="/"
      aria-label="Kokka Foundation, home"
      className={`logo-fx rounded${small ? ' logo-fx-sm' : ''}${playOnView ? ' logo-fx-waiting' : ''}`}
    >
      <span className="logo-fx-k" aria-hidden="true"><img src={lockup} alt="" /></span>
      <span className="logo-fx-window" aria-hidden="true">
        <span className="logo-fx-word"><img src={lockup} alt="" /></span>
      </span>
    </Link>
  )
}
