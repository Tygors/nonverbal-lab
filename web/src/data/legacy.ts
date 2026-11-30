/**
 * Map the old v0.2–v0.4 URLs onto the v0.5 query-param schema.
 *
 * Old patterns:
 *   ?only=lab|moves|mixamo|combo|live
 *   #emo=&src=&mode=&combo=
 *   #mgroup=&msrc=&mmode=&move=
 *   #mxgroup=&mx=
 *   #cemo=&cmove=&cmode=&cau=
 *
 * Returns a query string beginning with "?" or null when nothing needs to change.
 */
function parseOld(raw: string) {
  const params = new URLSearchParams()
  for (const part of raw.replace(/^\?|^#/, '').split('&')) {
    if (!part) continue
    const [rawKey, rawValue = ''] = part.split('=')
    const decode = (value: string) => {
      try {
        return decodeURIComponent(value.replace(/\+/g, '%2B'))
      } catch {
        return value
      }
    }
    params.set(decode(rawKey), decode(rawValue))
  }
  return params
}

export function migrateLegacyUrl(search: string, hash: string): string | null {
  const current = parseOld(search)
  if (current.has('view')) return null

  const oldOnly = current.get('only')
  const old = parseOld(hash)

  const knownHash =
    old.has('emo') ||
    old.has('src') ||
    old.has('combo') ||
    old.has('mgroup') ||
    old.has('msrc') ||
    old.has('move') ||
    old.has('mxgroup') ||
    old.has('mx') ||
    old.has('cemo') ||
    old.has('cmove') ||
    old.has('cau')

  if (!oldOnly && !knownHash) return null

  const next = new URLSearchParams()
  const lang = current.get('lang')
  if (lang) next.set('lang', lang)

  const set = (key: string, value: string | null | undefined) => {
    if (value) next.set(key, value)
  }

  const mapMode = (value: string | null) => {
    if (value === 'still') next.set('mode', 'still')
  }

  if (oldOnly === 'live') {
    next.set('view', 'live')
    set('model', current.get('model'))
    set('item', current.get('combo'))
    const intensity = current.get('intensity')
    if (intensity != null && !Number.isNaN(Number(intensity))) {
      const value = Math.max(0, Math.min(1, Number(intensity) / 100))
      next.set('intensity', value.toFixed(2))
    }
    for (const key of ['headYaw', 'headPitch', 'gazeYaw', 'gazePitch']) {
      set(key, current.get(key))
    }
    return `?${next.toString()}`
  }

  if (oldOnly === 'lab' || (!oldOnly && (old.has('emo') || old.has('src') || old.has('combo')))) {
    next.set('view', 'atlas')
    set('emotion', old.get('emo'))
    set('source', old.get('src'))
    set('item', old.get('combo'))
    mapMode(old.get('mode'))
    return `?${next.toString()}`
  }

  if (oldOnly === 'moves' || (!oldOnly && (old.has('mgroup') || old.has('msrc') || old.has('move')))) {
    next.set('view', 'movements')
    set('group', old.get('mgroup'))
    set('source', old.get('msrc'))
    set('item', old.get('move'))
    mapMode(old.get('mmode'))
    return `?${next.toString()}`
  }

  if (oldOnly === 'mixamo' || (!oldOnly && (old.has('mxgroup') || old.has('mx')))) {
    next.set('view', 'mixamo')
    set('group', old.get('mxgroup'))
    set('item', old.get('mx'))
    return `?${next.toString()}`
  }

  if (oldOnly === 'combo' || (!oldOnly && (old.has('cemo') || old.has('cmove') || old.has('cau')))) {
    next.set('view', 'au-moves')
    set('emotion', old.get('cemo'))
    set('movement', old.get('cmove'))
    set('item', old.get('cau'))
    mapMode(old.get('cmode'))
    return `?${next.toString()}`
  }

  return null
}
