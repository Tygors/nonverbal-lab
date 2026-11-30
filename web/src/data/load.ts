import { useQuery } from '@tanstack/react-query'
import type { ZodType } from 'zod'
import { assetUrl } from '@/lib/url'
import {
  ComboMovesFileSchema,
  CombosFileSchema,
  MixamoFileSchema,
  MovementsFileSchema,
  type Catalog,
} from './schemas'

async function read<T>(path: string, schema: ZodType<T>): Promise<T> {
  const response = await fetch(assetUrl(path))
  if (!response.ok) throw new Error(`${path}: HTTP ${response.status}`)
  const json = await response.json()
  return schema.parse(json)
}

export async function loadCatalog(): Promise<Catalog> {
  const [combos, movements, mixamo, combosMoves] = await Promise.all([
    read('data/combos.json', CombosFileSchema),
    read('data/movements.json', MovementsFileSchema),
    read('data/mixamo.json', MixamoFileSchema),
    read('data/combo_moves.json', ComboMovesFileSchema),
  ])
  return { combos, movements, mixamo, combosMoves }
}

export function useCatalog() {
  return useQuery({
    queryKey: ['catalog'],
    queryFn: loadCatalog,
    staleTime: Infinity,
    gcTime: Infinity,
    retry: 1,
  })
}
