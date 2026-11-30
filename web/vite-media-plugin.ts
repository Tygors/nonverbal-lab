import fs from 'node:fs'
import path from 'node:path'
import type { IncomingMessage, ServerResponse } from 'node:http'
import type { Plugin } from 'vite'

const REPO_ROOT = path.resolve(import.meta.dirname, '..')
const ROOTS = new Set(['data', 'media', 'assets'])

const TYPES: Record<string, string> = {
  '.mp4': 'video/mp4',
  '.webm': 'video/webm',
  '.webp': 'image/webp',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.svg': 'image/svg+xml',
  '.glb': 'model/gltf-binary',
  '.json': 'application/json; charset=utf-8',
  '.md': 'text/markdown; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
}

function blocked(rel: string) {
  const parts = rel.split(/[\\/]+/)
  return parts.some((p) => p === 'local' || p === '.git' || p === '..' || p.startsWith('_raw') || p.startsWith('.'))
}

function contentType(file: string) {
  return TYPES[path.extname(file).toLowerCase()] ?? 'application/octet-stream'
}

function parseRange(value: string, size: number) {
  const match = /^bytes=(\d*)-(\d*)$/.exec(value.trim())
  if (!match) return null
  const [, first, last] = match
  if (!first && !last) return null
  if (!first) {
    const length = Math.min(Number(last), size)
    return { start: size - length, end: size - 1 }
  }
  const start = Number(first)
  const end = last ? Math.min(Number(last), size - 1) : size - 1
  if (!Number.isFinite(start) || start >= size || start > end) return null
  return { start, end }
}

async function serve(req: IncomingMessage, res: ServerResponse, rel: string) {
  if (blocked(rel)) {
    res.statusCode = 403
    res.end('Forbidden')
    return
  }
  const file = path.resolve(REPO_ROOT, rel)
  if (!file.startsWith(REPO_ROOT + path.sep)) {
    res.statusCode = 403
    res.end('Forbidden')
    return
  }
  let stat: fs.Stats
  try {
    stat = await fs.promises.stat(file)
  } catch {
    res.statusCode = 404
    res.end('Not found')
    return
  }
  if (!stat.isFile()) {
    res.statusCode = 404
    res.end('Not found')
    return
  }

  res.setHeader('Content-Type', contentType(file))
  res.setHeader('Accept-Ranges', 'bytes')
  res.setHeader('Cache-Control', 'no-store')
  res.setHeader('Access-Control-Allow-Origin', '*')

  const range = req.headers.range
  if (range) {
    const parsed = parseRange(range, stat.size)
    if (!parsed) {
      res.statusCode = 416
      res.setHeader('Content-Range', `bytes */${stat.size}`)
      res.end()
      return
    }
    const { start, end } = parsed
    res.statusCode = 206
    res.setHeader('Content-Range', `bytes ${start}-${end}/${stat.size}`)
    res.setHeader('Content-Length', String(end - start + 1))
    if (req.method === 'HEAD') {
      res.end()
      return
    }
    fs.createReadStream(file, { start, end }).pipe(res)
    return
  }

  res.statusCode = 200
  res.setHeader('Content-Length', String(stat.size))
  if (req.method === 'HEAD') {
    res.end()
    return
  }
  fs.createReadStream(file).pipe(res)
}

export function mediaPlugin(): Plugin {
  return {
    name: 'nonverbal-media',
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        if (!req.url) return next()
        const url = new URL(req.url, 'http://localhost')
        const rel = decodeURIComponent(url.pathname.replace(/^\/+/, ''))
        const first = rel.split('/')[0]
        if (!ROOTS.has(first)) return next()
        serve(req, res, rel).catch(next)
      })
    },
  }
}
