import { existsSync } from 'node:fs'
import { join } from 'node:path'
import { defineConfig, type Plugin } from 'vite'
import react from '@vitejs/plugin-react'

// The build is prerendered into one HTML file per page (dist/mission/index.html, ...).
// Make `vite preview` serve /mission from that file, as the host does, instead of
// falling back to the home page.
const servePrerendered = (): Plugin => ({
  name: 'serve-prerendered',
  configurePreviewServer(server) {
    server.middlewares.use((req, _res, next) => {
      const path = (req.url ?? '/').split('?')[0].replace(/\/$/, '')
      if (path && existsSync(join('dist', path, 'index.html'))) req.url = `${path}/index.html`
      else if (path && !path.includes('.')) req.url = '/404.html'
      next()
    })
  },
})

export default defineConfig({
  plugins: [react(), servePrerendered()],
})
