import { useI18n } from '@/i18n/I18nProvider'
import { cn } from '@/lib/utils'
import { VIEWS, type ViewKey } from './views'

export function BottomTabs({ view, onView }: { view: ViewKey; onView: (view: ViewKey) => void }) {
  const { t } = useI18n()
  return (
    <nav className="glass fixed bottom-0 left-0 right-0 z-40 flex h-[62px] items-stretch border-x-0 border-b-0 px-1 pb-[env(safe-area-inset-bottom)] lg:hidden">
      {VIEWS.map((entry) => {
        const Icon = entry.icon
        const active = entry.key === view
        return (
          <button
            key={entry.key}
            type="button"
            onClick={() => onView(entry.key)}
            aria-current={active ? 'page' : undefined}
            className={cn(
              'flex min-w-0 flex-1 flex-col items-center justify-center gap-1 rounded-lg text-[8px] font-medium transition-colors',
              active ? 'text-accent-2' : 'text-dim-2',
            )}
          >
            <Icon size={16} />
            <span className="max-w-full truncate px-0.5">{t(entry.labelKey)}</span>
          </button>
        )
      })}
    </nav>
  )
}
