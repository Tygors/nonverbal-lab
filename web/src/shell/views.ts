import {
  Blend,
  Clapperboard,
  Grid2X2,
  Info,
  Orbit,
  ScanFace,
  type LucideIcon,
} from 'lucide-react'
import type { MessageKey } from '@/i18n/dict'

export type ViewKey = 'atlas' | 'movements' | 'mixamo' | 'au-moves' | 'live' | 'about'

export type ViewDefinition = {
  key: ViewKey
  labelKey: MessageKey
  icon: LucideIcon
}

export const VIEWS: ViewDefinition[] = [
  { key: 'atlas', labelKey: 'navAtlas', icon: Grid2X2 },
  { key: 'movements', labelKey: 'navMovements', icon: ScanFace },
  { key: 'mixamo', labelKey: 'navMixamo', icon: Clapperboard },
  { key: 'au-moves', labelKey: 'navAuMoves', icon: Blend },
  { key: 'live', labelKey: 'navLive', icon: Orbit },
  { key: 'about', labelKey: 'navAbout', icon: Info },
]

export function isView(value: string | null | undefined): value is ViewKey {
  return VIEWS.some((view) => view.key === value)
}
