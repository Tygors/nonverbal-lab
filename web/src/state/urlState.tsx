import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useMemo,
  useState,
  type ReactNode,
} from 'react'

type UpdateOptions = { replace?: boolean }
type Patch = Record<string, string | number | null | undefined>

type UrlContextValue = {
  params: URLSearchParams
  update: (patch: Patch, options?: UpdateOptions) => void
}

const UrlContext = createContext<UrlContextValue | null>(null)

function readParams() {
  return new URLSearchParams(window.location.search)
}

export function UrlProvider({ children }: { children: ReactNode }) {
  const [params, setParams] = useState(readParams)

  useEffect(() => {
    const onPop = () => setParams(readParams())
    window.addEventListener('popstate', onPop)
    return () => window.removeEventListener('popstate', onPop)
  }, [])

  const update = useCallback((patch: Patch, options: UpdateOptions = {}) => {
    const next = new URLSearchParams(window.location.search)
    for (const [key, value] of Object.entries(patch)) {
      if (value == null || value === '') next.delete(key)
      else next.set(key, String(value))
    }
    const search = next.toString()
    const url = `${window.location.pathname}${search ? `?${search}` : ''}${window.location.hash}`
    window.history[options.replace ? 'replaceState' : 'pushState'](null, '', url)
    setParams(next)
  }, [])

  const value = useMemo(() => ({ params, update }), [params, update])
  return <UrlContext.Provider value={value}>{children}</UrlContext.Provider>
}

export function useUrl() {
  const value = useContext(UrlContext)
  if (!value) throw new Error('useUrl must be used inside UrlProvider')
  return value
}
