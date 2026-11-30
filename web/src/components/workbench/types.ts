import type { ReactNode } from 'react'

export type WorkbenchModel = {
  key: string
  name: string
  supported: boolean
  clip?: string
  still?: string
  note?: string
}

export type DetailsField = { label: string; value: string }
export type DetailsKey = { name: string; value: number }

export type WorkbenchDetails = {
  definition?: string
  note?: string
  fields?: DetailsField[]
  keys?: DetailsKey[]
}

export type WorkbenchItem = {
  id: string
  title: string
  subtitle?: string
  source?: string
  tags: string[]
  thumbnail?: string
  badge?: string
  models: WorkbenchModel[]
  details: WorkbenchDetails
  compare?: { label: string; src: string }
}

export type FilterOption = { value: string; label: string; count?: number }
export type FilterGroup = {
  key: string
  label: string
  value: string
  options: FilterOption[]
  onChange: (value: string) => void
}

export type WorkbenchAction = { label: string; icon?: ReactNode; onClick: () => void }
