/** @type {import('tailwindcss').Config} */
// The Kokka & Company system in the Foundation's forest-green colourway
// (brand/colors/foundation.json). Sections alternate between two tones, set in
// src/index.css: dark (evergreen, the main colour) and paper (off-white). Components
// use the `ink-*`, `line` and `surface` roles, so they read correctly on either tone.
const role = (name) => `rgb(var(--${name}) / <alpha-value>)`

export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        serif: ['"Playfair Display"', 'Georgia', 'serif'],
      },
      colors: {
        ink: {
          heading: role('ink-heading'),
          body: role('ink-body'),
          accent: role('ink-accent'),
          muted: role('ink-muted'),
          'on-accent': role('ink-on-accent'),
        },
        line: role('line'),
        surface: role('surface'),
      },
      // One easing and one interaction duration for the whole site.
      transitionDuration: { DEFAULT: '200ms' },
      transitionTimingFunction: { DEFAULT: 'cubic-bezier(0.22, 1, 0.36, 1)' },
    },
  },
  plugins: [],
}
