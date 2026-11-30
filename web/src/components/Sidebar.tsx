import { Search, SlidersHorizontal, X } from 'lucide-react'
import { useI18n } from '@/i18n/I18nProvider'
import { Chip } from '@/components/ui/Chip'
import { Input } from '@/components/ui/Input'
import { cn } from '@/lib/utils'
import type { FilterGroup, WorkbenchItem } from './workbench/types'

export function Sidebar({
  items,
  selectedId,
  onSelect,
  query,
  onQueryChange,
  filters,
  total,
  onClear,
}: {
  items: WorkbenchItem[]
  selectedId?: string
  onSelect: (id: string) => void
  query: string
  onQueryChange: (value: string) => void
  filters: FilterGroup[]
  total: number
  onClear: () => void
}) {
  const { t } = useI18n()

  return (
    <div className="flex h-full min-h-0 flex-col">
      <div className="border-b border-line p-3">
        <div className="relative">
          <Search size={13} className="pointer-events-none absolute left-2.5 top-1/2 -translate-y-1/2 text-dim-2" />
          <Input
            value={query}
            onChange={(event) => onQueryChange(event.target.value)}
            placeholder={t('searchPlaceholder')}
            aria-label={t('search')}
            className="pl-8 pr-8"
          />
          {query ? (
            <button
              type="button"
              onClick={() => onQueryChange('')}
              aria-label={t('clearFilters')}
              className="absolute right-2 top-1/2 -translate-y-1/2 rounded p-0.5 text-dim-2 hover:text-fg"
            >
              <X size={12} />
            </button>
          ) : null}
        </div>

        <div className="mt-3 space-y-2.5">
          {filters.map((filter) => (
            <div key={filter.key}>
              <div className="mb-1 flex items-center justify-between">
                <span className="text-[9px] uppercase tracking-[0.14em] text-dim-2">{filter.label}</span>
              </div>
              <div className="flex flex-wrap gap-1">
                {filter.options.map((option) => (
                  <Chip
                    key={option.value}
                    active={filter.value === option.value}
                    count={option.count}
                    onClick={() => filter.onChange(option.value)}
                    className="h-7 px-2 text-[10px]"
                  >
                    {option.label}
                  </Chip>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>

      <div className="flex items-center justify-between border-b border-line px-3 py-2">
        <span className="inline-flex items-center gap-1.5 text-[10px] text-dim">
          <SlidersHorizontal size={11} />
          {items.length} {items.length === 1 ? t('resultOne') : t('resultCount')}
          {items.length !== total ? <span className="text-dim-2">/ {total}</span> : null}
        </span>
        <button type="button" onClick={onClear} className="text-[10px] text-dim-2 underline-offset-2 hover:text-fg hover:underline">
          {t('clearFilters')}
        </button>
      </div>

      <div className="min-h-0 flex-1 overflow-y-auto p-1.5">
        {items.length ? (
          <div className="space-y-0.5">
            {items.map((item) => {
              const active = item.id === selectedId
              return (
                <button
                  key={item.id}
                  type="button"
                  data-testid={`list-item-${item.id}`}
                  onClick={() => onSelect(item.id)}
                  className={cn(
                    'relative flex w-full items-center gap-2.5 rounded-lg border px-2 py-2 text-left transition-colors',
                    active
                      ? 'border-accent/25 bg-accent/[.075]'
                      : 'border-transparent hover:border-line-2 hover:bg-white/[.03]',
                  )}
                >
                  {active ? <span className="absolute left-0 top-2 bottom-2 w-0.5 rounded-full bg-accent" /> : null}
                  <span className="h-10 w-8 shrink-0 overflow-hidden rounded-md border border-line bg-black/50">
                    {item.thumbnail ? (
                      <img src={item.thumbnail} alt="" loading="lazy" className="h-full w-full object-cover" />
                    ) : (
                      <span className="flex h-full w-full items-center justify-center bg-gradient-to-br from-accent/20 to-transparent text-[9px] text-dim">
                        {item.title.slice(0, 2)}
                      </span>
                    )}
                  </span>
                  <span className="min-w-0 flex-1">
                    <span className={cn('block truncate text-[11px] font-medium', active ? 'text-fg' : 'text-[#d6dbe5]')}>
                      {item.title}
                    </span>
                    <span className="mt-0.5 block truncate text-[9px] text-dim-2">{item.subtitle}</span>
                    <span className="mt-1 flex flex-wrap gap-1">
                      {item.tags.slice(0, 2).map((tag) => (
                        <span key={tag} className="text-[8px] uppercase tracking-wide text-dim-2">
                          {tag}
                        </span>
                      ))}
                    </span>
                  </span>
                  {item.badge ? <span className="mono shrink-0 text-[8px] text-dim-2">{item.badge}</span> : null}
                </button>
              )
            })}
          </div>
        ) : (
          <div className="px-3 py-10 text-center text-[11px] text-dim-2">{t('empty')}</div>
        )}
      </div>
    </div>
  )
}
