import { useCallback } from 'react'
import { useUrl } from '@/state/urlState'

export type WorkspaceView = 'atlas' | 'movements' | 'mixamo' | 'au-moves' | 'live' | 'about'

export function useWorkspaceUrl(view: WorkspaceView) {
  const { params, update } = useUrl()
  const item = params.get('item') ?? undefined
  const mode: 'video' | 'still' = params.get('mode') === 'still' ? 'still' : 'video'

  const value = useCallback(
    (key: string, fallback = 'all') => params.get(key) ?? fallback,
    [params],
  )

  const select = useCallback(
    (id: string) => {
      update({ view, item: id })
    },
    [update, view],
  )

  const setMode = useCallback(
    (next: 'video' | 'still') => {
      update({ view, mode: next === 'still' ? 'still' : null }, { replace: true })
    },
    [update, view],
  )

  const setFilters = useCallback(
    (patch: Record<string, string | null>) => {
      update({ view, item: null, ...patch }, { replace: true })
    },
    [update, view],
  )

  const clear = useCallback(
    (keys: string[]) => {
      const patch: Record<string, null> = { item: null }
      for (const key of keys) patch[key] = null
      update({ view, ...patch }, { replace: true })
    },
    [update, view],
  )

  return { params, item, mode, value, select, setMode, setFilters, clear }
}
