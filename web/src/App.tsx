import { lazy, Suspense, useEffect, useMemo, useState } from 'react'
import { AlertTriangle, RefreshCw } from 'lucide-react'
import { useCatalog } from '@/data/load'
import { useI18n } from '@/i18n/I18nProvider'
import { useUrl } from '@/state/urlState'
import { Button } from '@/components/ui/Button'
import { LoadingBlock } from '@/components/ui/Skeleton'
import { BottomTabs } from '@/shell/BottomTabs'
import { CommandPalette } from '@/shell/CommandPalette'
import { HelpDialog } from '@/shell/HelpDialog'
import { TopBar } from '@/shell/TopBar'
import { isView, VIEWS, type ViewKey } from '@/shell/views'
import { AtlasWorkspace } from '@/workspaces/Atlas'
import { MovementsWorkspace } from '@/workspaces/Movements'
import { MixamoWorkspace } from '@/workspaces/Mixamo'
import { AuMovesWorkspace } from '@/workspaces/AuMoves'
import { AboutWorkspace } from '@/workspaces/About'

const LiveWorkspace = lazy(() =>
  import('@/workspaces/Live').then((module) => ({ default: module.LiveWorkspace })),
)

function CatalogSkeleton() {
  return (
    <div className="flex h-full min-h-0">
      <div className="hidden w-[286px] shrink-0 border-r border-line p-3 lg:block">
        <div className="skeleton h-9 w-full" />
        <div className="mt-3 space-y-2">
          <div className="skeleton h-7 w-4/5" />
          <div className="skeleton h-7 w-3/5" />
        </div>
        <div className="mt-4 space-y-1.5">
          {Array.from({ length: 8 }).map((_, index) => (
            <div key={index} className="flex items-center gap-2 rounded-lg p-2">
              <div className="skeleton h-10 w-8" />
              <div className="flex-1 space-y-1">
                <div className="skeleton h-2.5 w-2/3" />
                <div className="skeleton h-2 w-1/2" />
              </div>
            </div>
          ))}
        </div>
      </div>
      <div className="min-w-0 flex-1 overflow-hidden p-5">
        <div className="skeleton h-3 w-28" />
        <div className="skeleton mt-3 h-7 w-64" />
        <div className="skeleton mt-2 h-3 w-[420px] max-w-full" />
        <div className="mt-6 grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
          {Array.from({ length: 3 }).map((_, index) => (
            <div key={index} className="overflow-hidden rounded-xl border border-line">
              <div className="skeleton h-8 rounded-none" />
              <div className="skeleton aspect-[600/734] rounded-none" />
            </div>
          ))}
        </div>
        <div className="skeleton mt-3 h-12 w-full" />
      </div>
    </div>
  )
}

export default function App() {
  const { params, update } = useUrl()
  const { t } = useI18n()
  const { data: catalog, isLoading, isError, refetch } = useCatalog()
  const [paletteOpen, setPaletteOpen] = useState(false)
  const [helpOpen, setHelpOpen] = useState(false)

  const requested = params.get('view')
  const view: ViewKey = isView(requested) ? requested : 'atlas'

  useEffect(() => {
    if (!isView(requested)) update({ view: 'atlas' }, { replace: true })
  }, [requested, update])

  const goView = (next: ViewKey) => {
    if (next === view) return
    update(
      {
        view: next,
        item: null,
        emotion: null,
        source: null,
        group: null,
        movement: null,
        mode: null,
      },
      { replace: false },
    )
  }

  const openItem = (nextView: ViewKey, id: string) => {
    update(
      {
        view: nextView,
        item: id,
        emotion: null,
        source: null,
        group: null,
        movement: null,
        mode: null,
      },
      { replace: false },
    )
  }

  useEffect(() => {
    const titles: Record<ViewKey, string> = {
      atlas: t('atlasTitle'),
      movements: t('movementsTitle'),
      mixamo: t('mixamoTitle'),
      'au-moves': t('auMovesTitle'),
      live: t('liveTitle'),
      about: t('aboutTitle'),
    }
    document.title = `${titles[view]} · Nonverbal Lab`
  }, [t, view])

  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      const target = event.target as HTMLElement | null
      const typing = Boolean(target?.closest('input, textarea, select, [contenteditable="true"]'))
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
        event.preventDefault()
        setPaletteOpen(true)
        return
      }
      if (typing || event.metaKey || event.ctrlKey || event.altKey) return
      if (event.key === '?') {
        event.preventDefault()
        setHelpOpen(true)
        return
      }
      if (event.key === '/') {
        event.preventDefault()
        setPaletteOpen(true)
        return
      }
      const index = Number(event.key) - 1
      if (Number.isInteger(index) && index >= 0 && index < VIEWS.length && !document.querySelector('[role="dialog"]')) {
        event.preventDefault()
        goView(VIEWS[index].key)
      }
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  })

  const content = useMemo(() => {
    if (isLoading) return <CatalogSkeleton />
    if (isError || !catalog) {
      return (
        <div className="flex h-full items-center justify-center p-6">
          <div className="panel max-w-[420px] p-6 text-center">
            <AlertTriangle size={22} className="mx-auto text-amber" />
            <h2 className="mt-3 text-[14px] font-medium text-fg">{t('catalogError')}</h2>
            <p className="mt-1 text-[11px] text-dim">{t('error')}</p>
            <Button className="mt-4" variant="secondary" onClick={() => void refetch()}>
              <RefreshCw size={13} /> {t('retry')}
            </Button>
          </div>
        </div>
      )
    }
    switch (view) {
      case 'movements':
        return <MovementsWorkspace catalog={catalog} />
      case 'mixamo':
        return <MixamoWorkspace catalog={catalog} />
      case 'au-moves':
        return <AuMovesWorkspace catalog={catalog} />
      case 'live':
        return (
          <Suspense fallback={<LoadingBlock label={t('liveLoading')} />}>
            <LiveWorkspace catalog={catalog} />
          </Suspense>
        )
      case 'about':
        return <AboutWorkspace catalog={catalog} />
      case 'atlas':
      default:
        return <AtlasWorkspace catalog={catalog} />
    }
  }, [catalog, isError, isLoading, refetch, t, view])

  return (
    <div className="flex h-dvh flex-col overflow-hidden">
      <TopBar
        view={view}
        onView={goView}
        onCommand={() => setPaletteOpen(true)}
        onHelp={() => setHelpOpen(true)}
        onAbout={() => goView('about')}
      />
      <main className="min-h-0 flex-1">{content}</main>
      <BottomTabs view={view} onView={goView} />
      <CommandPalette
        open={paletteOpen}
        onOpenChange={setPaletteOpen}
        catalog={catalog}
        onView={goView}
        onOpenItem={openItem}
        onHelp={() => setHelpOpen(true)}
      />
      <HelpDialog open={helpOpen} onOpenChange={setHelpOpen} />
    </div>
  )
}
