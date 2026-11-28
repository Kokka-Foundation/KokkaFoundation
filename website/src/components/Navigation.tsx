import { RiCloseLine, RiMenuLine } from '@remixicon/react'
import { useEffect, useState } from 'react'
import { NavLink, useLocation } from 'react-router-dom'
import Logo from './Logo'

const links = [
  { to: '/about', label: 'About' },
  { to: '/mission', label: 'Mission' },
  { to: '/projects', label: 'Projects' },
]

export default function Navigation() {
  const [open, setOpen] = useState(false)
  const { pathname } = useLocation()
  useEffect(() => setOpen(false), [pathname])

  return (
    <nav className="tone-dark fixed w-full z-50 border-b border-line/10" aria-label="Main">
      <div className="max-w-7xl mx-auto px-6 lg:px-8">
        <div className="flex justify-between items-center h-24">
          <Logo />

          <div className="hidden lg:flex items-center gap-8">
            {links.map((l) => (
              <NavLink key={l.to} to={l.to} className="nav-item text-sm font-medium tracking-wide text-ink-body transition-colors hover:text-ink-heading">
                <span className="nav-label" data-label={l.label}>{l.label}</span>
              </NavLink>
            ))}
            <NavLink
              to="/get-involved"
              className={({ isActive }) =>
                `border px-4 py-2 text-sm font-semibold tracking-wide rounded transition-colors ${
                  isActive
                    ? 'border-ink-accent bg-ink-accent text-ink-on-accent'
                    : 'border-ink-accent/40 text-ink-accent hover:border-ink-accent hover:bg-ink-accent hover:text-ink-on-accent'
                }`
              }
            >
              Get Involved
            </NavLink>
          </div>

          <button
            className="lg:hidden text-ink-body p-2 -mr-2 rounded"
            onClick={() => setOpen(!open)}
            aria-label={open ? 'Close menu' : 'Open menu'}
            aria-expanded={open}
          >
            {open ? <RiCloseLine size={24} /> : <RiMenuLine size={24} />}
          </button>
        </div>
      </div>

      {open && (
        <div className="lg:hidden border-t border-line/10">
          <div className="px-6 py-6 space-y-5">
            {[...links, { to: '/get-involved', label: 'Get Involved' }].map((l) => (
              <NavLink
                key={l.to}
                to={l.to}
                className={({ isActive }) => `block text-sm tracking-wide ${isActive ? 'text-ink-accent font-semibold' : 'text-ink-body font-medium'}`}
              >
                {l.label}
              </NavLink>
            ))}
          </div>
        </div>
      )}
    </nav>
  )
}
