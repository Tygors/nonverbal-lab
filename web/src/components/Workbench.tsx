import Fuse from 'fuse.js'
import { Copy, Maximize2, PanelLeft, Shuffle, Sparkles } from 'lucide-react'
import { useEffect, useMemo, useRef, useState, type ReactNode } from 'react'
import { toast } from 'sonner'
import { useI18n } from '@/i18n/I18nProvider'
import { PlayerProvider, usePlayer } from '@/player/PlayerProvider'
import { Transport } from '@/player/Transport'
import type { ClipDescriptor } from '@/data/media'
import { Badge } from '@/components/ui/Badge'
import { Button } from '@/components/ui/Button'
import { Dialog, DialogContent } from '@/components/ui/Dialog'
import { Segmented } from '@/components/ui/Segmented'
import { Tooltip } from '@/components/ui/Tooltip'
import { cn } from '@/lib/utils'
import { CompareDialog } from './CompareDialog'
import { DetailsPanel } from './DetailsPanel'
import { FocusDialog } from './FocusDialog'
import { ModelCard } from './ModelCard'
import { Sidebar } from './Sidebar'
import type { FilterGroup, WorkbenchItem } from './workbench/types'

function useCopyLink() {
  const { t } = useI18n()
  return async () => {
    try {
      await navigator.clipboard.writeText(window.location.href)
      toast.success(t('copied'))
    } catch {
      toast.message(window.location.href)
    }
  }
}

function KeyboardBridge({ mode }: { mode: 'video' | 'still' }) {
  const player = usePlayer()
  const playerRef = useRef(player)
  useEffect(() => {
    playerRef.current = player
  }, [player])

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (event.defaultPrevented || event.metaKey || event.ctrlKey || event.altKey) return
      const target = event.target as HTMLElement | null
      if (target?.closest('input, textarea, select, [contenteditable="true"]')) return
      if (document.querySelector('[role="dialog"]')) return
      if (mode !== 'video') return
      const current = playerRef.current
      switch (event.key) {
        case ' ':
          event.preventDefault()
          current.toggle()
          break
        case 'ArrowLeft':
          event.preventDefault()
          current.step(-1)
          break
        case 'ArrowRight':
          event.preventDefault()
          current.step(1)
          break
        case 'r':
        case 'R':
        case 's':
        case 'S':
          event.preventDefault()
          current.sync()
          break
        case 'l':
        case 'L':
          event.preventDefault()
          current.setLoop(!current.loop)
          break
        default:
          break
      }
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [mode])
  return null
}

function Stage({
  item,
  mode,
  descriptor,
  onFocus,
}: {
  item: WorkbenchItem
  mode: 'video' | 'still'
  descriptor: ClipDescriptor
  onFocus: () => void
}) {
  return (
    <>
      <div
        className={cn(
          'grid gap-2.5',
          item.models.length === 2 ? 'grid-cols-1 sm:grid-cols-2' : 'grid-cols-1 sm:grid-cols-2 xl:grid-cols-3',
        )}
      >
        {item.models.map((model) => (
          <ModelCard key={model.key} model={model} mode={mode} badge={item.badge} onFocus={onFocus} />
        ))}
      </div>
      {mode === 'video' ? (
        <div className="mt-3">
          <Transport />
        </div>
      ) : null}
    </>
  )
}

export function Workbench({
  kicker,
  title,
  subtitle,
  items,
  selectedId,
  selectedItem,
  onSelect,
  filters,
  mode,
  onModeChange,
  descriptor,
  total,
  onClear,
  extraActions,
  compare,
}: {
  kicker: string
  title: string
  subtitle: string
  items: WorkbenchItem[]
  selectedId?: string
  selectedItem?: WorkbenchItem | null
  onSelect: (id: string) => void
  filters: FilterGroup[]
  mode: 'video' | 'still'
  onModeChange: (mode: 'video' | 'still') => void
  descriptor: ClipDescriptor
  total: number
  onClear: () => void
  extraActions?: ReactNode
  compare?: { label: string; src: string } | null
}) {
  const { t } = useI18n()
  const copy = useCopyLink()
  const [query, setQuery] = useState('')
  const [mobileFilters, setMobileFilters] = useState(false)
  const [focusOpen, setFocusOpen] = useState(false)
  const [compareOpen, setCompareOpen] = useState(false)

  const fuse = useMemo(
    () =>
      new Fuse(items, {
        keys: ['title', 'subtitle', 'source', 'tags', 'details.definition', 'details.note'],
        threshold: 0.38,
        ignoreLocation: true,
      }),
    [items],
  )
  const visible = useMemo(() => (query.trim() ? fuse.search(query.trim()).map((hit) => hit.item) : items), [fuse, items, query])
  const current = useMemo(
    () => selectedItem ?? items.find((item) => item.id === selectedId) ?? items[0],
    [items, selectedId, selectedItem],
  )

  const choose = (id: string) => {
    onSelect(id)
    setMobileFilters(false)
  }

  if (!current) {
    return (
      <div className="flex h-full items-center justify-center p-8 text-center text-[12px] text-dim">
        {t('empty')}
      </div>
    )
  }

  return (
    <div className="flex h-full min-h-0">
      <aside className="hidden w-[286px] shrink-0 border-r border-line bg-panel/30 lg:block">
        <Sidebar
          items={visible}
          selectedId={current.id}
          onSelect={choose}
          query={query}
          onQueryChange={setQuery}
          filters={filters}
          total={total}
          onClear={() => {
            onClear()
            setQuery('')
          }}
        />
      </aside>

      <main className="min-w-0 flex-1 overflow-y-auto">
        <div className="mx-auto w-full max-w-[1500px] px-4 pb-24 pt-5 sm:px-6 lg:pb-8">
          <header className="mb-4 flex flex-col gap-3">
            <div className="flex flex-wrap items-start justify-between gap-3">
              <div className="min-w-0">
                <p className="mono text-[10px] uppercase tracking-[0.18em] text-dim-2">{kicker}</p>
                <div className="mt-1 flex flex-wrap items-baseline gap-2">
                  <h1 className="text-[24px] font-semibold tracking-tight text-fg sm:text-[28px]">{title}</h1>
                  <Badge tone="neutral">{items.length} / {total}</Badge>
                </div>
                <p className="mt-1 max-w-[720px] text-[12px] leading-relaxed text-dim">{subtitle}</p>
              </div>
              <div className="flex flex-wrap items-center gap-1.5">
                <Segmented
                  ariaLabel={t('mode')}
                  value={mode}
                  onChange={(next) => onModeChange(next)}
                  options={[
                    { value: 'video', label: t('video') },
                    { value: 'still', label: t('still') },
                  ]}
                />
                <Button variant="ghost" size="iconSm" className="lg:hidden" onClick={() => setMobileFilters(true)} aria-label={t('filters')}>
                  <PanelLeft size={15} />
                </Button>
                <Tooltip content={t('random')}>
                  <Button
                    variant="ghost"
                    size="iconSm"
                    onClick={() => {
                      const pick = items[Math.floor(Math.random() * items.length)]
                      if (pick) choose(pick.id)
                    }}
                    aria-label={t('random')}
                  >
                    <Shuffle size={14} />
                  </Button>
                </Tooltip>
                {compare ? (
                  <Tooltip content={t('compareReel')}>
                    <Button variant="ghost" size="iconSm" onClick={() => setCompareOpen(true)} aria-label={t('compareReel')}>
                      <Sparkles size={14} />
                    </Button>
                  </Tooltip>
                ) : null}
                <Tooltip content={t('share')}>
                  <Button variant="ghost" size="iconSm" onClick={copy} aria-label={t('share')}>
                    <Copy size={14} />
                  </Button>
                </Tooltip>
                <Tooltip content={t('focus')}>
                  <Button variant="ghost" size="iconSm" onClick={() => setFocusOpen(true)} aria-label={t('focus')}>
                    <Maximize2 size={14} />
                  </Button>
                </Tooltip>
                {extraActions}
              </div>
            </div>
          </header>

          <div className="flex flex-col gap-4 xl:flex-row xl:items-start">
            <div className="min-w-0 flex-1">
              <PlayerProvider descriptor={descriptor} mode={mode} resetKey={current.id}>
                <Stage item={current} mode={mode} descriptor={descriptor} onFocus={() => setFocusOpen(true)} />
                <KeyboardBridge mode={mode} />
              </PlayerProvider>
            </div>
            <div className="w-full shrink-0 xl:w-[286px]">
              <DetailsPanel item={current} onShare={copy} />
            </div>
          </div>
        </div>
      </main>

      <Dialog open={mobileFilters} onOpenChange={setMobileFilters}>
        <DialogContent title={t('filters')} className="h-[82dvh] max-w-[420px]" showClose>
          <div className="-m-5 h-[calc(82dvh-68px)]">
            <Sidebar
              items={visible}
              selectedId={current.id}
              onSelect={choose}
              query={query}
              onQueryChange={setQuery}
              filters={filters}
              total={total}
              onClear={() => {
                onClear()
                setQuery('')
              }}
            />
          </div>
        </DialogContent>
      </Dialog>

      <FocusDialog
        item={current}
        open={focusOpen}
        onOpenChange={setFocusOpen}
        mode={mode}
        descriptor={descriptor}
      />
      {compare ? (
        <CompareDialog
          open={compareOpen}
          onOpenChange={setCompareOpen}
          title={compare.label}
          src={compare.src}
        />
      ) : null}
    </div>
  )
}
