// Writes a static HTML file for every page, so the content is in the HTML itself
// (readable without JavaScript, by search engines and by link previews), plus
// sitemap.xml and robots.txt. Run after `vite build` and the SSR build; see the
// "build" script in package.json.
import { mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const ORIGIN = 'https://kokkafoundation.org'
const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const dist = join(root, 'dist')
const ssrDir = join(root, 'dist-ssr')
const { render, PAGES, titleFor, descriptionFor } = await import(pathToFileURL(join(ssrDir, 'entry-server.js')).href)
const template = readFileSync(join(dist, 'index.html'), 'utf8')
const esc = (s) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;')

// Who the Foundation is, for search engines (Virgil C2). No street address: the
// Foundation has no public premises.
const structuredData = JSON.stringify({
  '@context': 'https://schema.org',
  '@type': 'NGO',
  name: 'Kokka Foundation',
  url: ORIGIN,
  logo: `${ORIGIN}/icon-512.png`,
  slogan: 'Modernization and Accountability for Public Services',
  areaServed: { '@type': 'City', name: 'Pittsburgh, Pennsylvania' },
})

const page = (url, file) => {
  const canonical = ORIGIN + (url === '/' ? '/' : url)
  const title = esc(titleFor(url))
  const description = esc(descriptionFor(url))
  const html = template
    .replace('<div id="root"></div>', `<div id="root">${render(url)}</div>`)
    .replace(/<title>.*?<\/title>/, `<title>${title}</title>`)
    .replace(/<meta name="description" content="[^"]*" \/>/, `<meta name="description" content="${description}" />`)
    .replace(/<meta property="og:title" content="[^"]*" \/>/, `<meta property="og:title" content="${title}" />`)
    .replace(/<meta property="og:description" content="[^"]*" \/>/, `<meta property="og:description" content="${description}" />`)
    .replace('</head>', `    <meta property="og:url" content="${canonical}" />\n    <link rel="canonical" href="${canonical}" />\n    <script type="application/ld+json">${structuredData}</script>\n  </head>`)
  const out = join(dist, file)
  mkdirSync(dirname(out), { recursive: true })
  writeFileSync(out, html)
  console.log(`prerendered ${url} -> ${file}`)
}

for (const url of PAGES) page(url, url === '/' ? 'index.html' : `${url.slice(1)}/index.html`)
page('/404', '404.html')

writeFileSync(join(dist, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${PAGES.map((u) => `  <url><loc>${ORIGIN}${u}</loc></url>`).join('\n')}
</urlset>
`)
writeFileSync(join(dist, 'robots.txt'), `User-agent: *\nAllow: /\n\nSitemap: ${ORIGIN}/sitemap.xml\n`)
rmSync(ssrDir, { recursive: true, force: true })
