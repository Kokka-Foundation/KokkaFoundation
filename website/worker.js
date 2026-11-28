// Serves /media/* with HTTP range support. Workers static assets always answer
// 200 with the whole file, and Safari on iPhone and iPad won't play video
// unless the server can return byte ranges (206). Everything else is served
// straight from static assets without running this script.
export default {
  async fetch(request, env) {
    const res = await env.ASSETS.fetch(request)
    const range = request.headers.get('Range')
    if (res.status !== 200) return res
    const headers = new Headers(res.headers)
    headers.set('Accept-Ranges', 'bytes')
    if (!range) return new Response(res.body, { status: 200, headers })

    const m = /^bytes=(\d*)-(\d*)$/.exec(range.trim())
    const body = await res.arrayBuffer()
    const size = body.byteLength
    let start, end
    if (m && m[1] !== '') {
      start = Number(m[1])
      end = m[2] !== '' ? Math.min(Number(m[2]), size - 1) : size - 1
    } else if (m && m[2] !== '') {
      start = Math.max(size - Number(m[2]), 0)
      end = size - 1
    }
    if (start === undefined || start > end || start >= size) {
      headers.set('Content-Range', `bytes */${size}`)
      headers.delete('Content-Length')
      return new Response(null, { status: 416, headers })
    }
    headers.set('Content-Range', `bytes ${start}-${end}/${size}`)
    headers.set('Content-Length', String(end - start + 1))
    return new Response(body.slice(start, end + 1), { status: 206, headers })
  },
}
