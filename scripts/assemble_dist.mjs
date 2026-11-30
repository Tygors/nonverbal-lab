#!/usr/bin/env node
/**
 * Assemble the GitHub Pages artifact:
 *   - the Vite build from web/dist
 *   - only git-tracked data/, media/, assets/, docs/ and license files
 *   - no local/, media/_raw*, assets/vendor, or Mixamo FBX
 */
import { execFileSync } from 'node:child_process'
import fs from 'node:fs'
import path from 'node:path'

const ROOT = path.resolve(import.meta.dirname, '..')
const APP = path.join(ROOT, 'web/dist')
const DIST = path.join(ROOT, 'dist')

if (!fs.existsSync(path.join(APP, 'index.html'))) {
  console.error('web/dist/index.html is missing; run `npm run build` in web/ first.')
  process.exit(1)
}

fs.rmSync(DIST, { recursive: true, force: true })
fs.mkdirSync(DIST, { recursive: true })
fs.cpSync(APP, DIST, { recursive: true })

const tracked = execFileSync('git', ['ls-files', '-z'], { cwd: ROOT })
  .toString()
  .split('\0')
  .filter(Boolean)

const prefixes = ['data/', 'media/', 'assets/', 'docs/']
const extraFiles = new Set(['NOTICE.md', 'LICENSE', 'DATA-LICENSE.md', 'CITATION.cff'])
let copied = 0
let bytes = 0

for (const relative of tracked) {
  const allowed = prefixes.some((prefix) => relative.startsWith(prefix)) || extraFiles.has(relative)
  if (!allowed) continue
  if (relative.startsWith('assets/vendor/')) continue
  if (relative.split('/').includes('local') || relative.includes('_raw') || relative.endsWith('.fbx')) {
    throw new Error(`Refusing to copy scratch or raw animation file: ${relative}`)
  }
  const source = path.join(ROOT, relative)
  if (!fs.existsSync(source)) continue
  const destination = path.join(DIST, relative)
  fs.mkdirSync(path.dirname(destination), { recursive: true })
  fs.copyFileSync(source, destination)
  const stat = fs.statSync(destination)
  bytes += stat.size
  copied += 1
}

const threeLicense = path.join(ROOT, 'web/node_modules/three/LICENSE')
if (fs.existsSync(threeLicense)) {
  const target = path.join(DIST, 'THIRD_PARTY_LICENSES/three-LICENSE.txt')
  fs.mkdirSync(path.dirname(target), { recursive: true })
  fs.copyFileSync(threeLicense, target)
}

const og = path.join(ROOT, 'screenshots/hero_en.png')
if (fs.existsSync(og)) {
  fs.copyFileSync(og, path.join(DIST, 'og.png'))
}

fs.copyFileSync(path.join(DIST, 'index.html'), path.join(DIST, '404.html'))
fs.writeFileSync(path.join(DIST, '.nojekyll'), '')

const total = bytes + fs.statSync(path.join(DIST, 'index.html')).size
if (total > 900 * 1024 * 1024) {
  throw new Error(`The assembled site is too large for the Pages budget (${Math.round(total / 1024 / 1024)} MB).`)
}

console.log(
  `Assembled ${copied} tracked files (${Math.round(bytes / 1024 / 1024)} MB) into ${path.relative(ROOT, DIST)}.`,
)
