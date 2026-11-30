const BASE = import.meta.env.BASE_URL || '/'

/** Resolve a repository-relative media/data path against the Vite base. */
export function assetUrl(path: string) {
  return `${BASE.replace(/\/$/, '')}/${path.replace(/^\//, '')}`
}

/** Read a query parameter from a URLSearchParams-like object. */
export function param(params: URLSearchParams, key: string) {
  return params.get(key) ?? undefined
}

/** Build a query string without empty values. */
export function queryString(values: Record<string, string | number | null | undefined>) {
  const params = new URLSearchParams()
  for (const [key, value] of Object.entries(values)) {
    if (value == null || value === '') continue
    params.set(key, String(value))
  }
  return params.toString()
}
