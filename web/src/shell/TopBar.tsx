import { CircleHelp, Search } from 'lucide-react'
import { motion } from 'motion/react'
import { useI18n } from '@/i18n/I18nProvider'
import { Button } from '@/components/ui/Button'
import { Tooltip } from '@/components/ui/Tooltip'
import { cn } from '@/lib/utils'
import { GithubMark } from './GithubMark'
import { Logo } from './Logo'
import { VIEWS, type ViewKey } from './views'

export function TopBar({
  view,
  onView,
  onCommand,
  onHelp,
  onAbout,
}: {
  view: ViewKey
  onView: (view: ViewKey) => void
  onCommand: () => void
  onHelp: () => void
  onAbout: () => void
}) {
  const { t, lang, toggle } = useI18n()

  return (
    <header className="z-40 flex h-14 shrink-0 items-center gap-3 border-b border-line bg-bg/80 px-3 backdrop-blur-xl sm:px-5">
      <button type="button" onClick={onAbout} className="flex shrink-0 items-center gap-2 text-left">
        <Logo />
        <span className="hidden sm:block">
          <span className="block text-[13px] font-semibold leading-none tracking-tight text-fg">
            {t('appName')}
          </span>
          <span className="mono mt-1 block text-[8px] uppercase tracking-[0.16em] text-dim-2">
            workbench · v0.5
          </span>
        </span>
      </button>

      <nav className="no-scrollbar ml-2 hidden min-w-0 flex-1 items-center gap-0.5 overflow-x-auto lg:flex">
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
                'relative inline-flex h-8 items-center gap-1.5 rounded-lg px-2.5 text-[11px] font-medium transition-colors',
                active ? 'text-fg' : 'text-dim hover:text-fg',
              )}
            >
              {active ? (
                <motion.span
                  layoutId="workspace-active"
                  className="absolute inset-0 rounded-lg border border-white/[.06] bg-white/[.055]"
                  transition={{ type: 'spring', stiffness: 380, damping: 32 }}
                />
              ) : null}
              <Icon size={13} className="relative" />
              <span className="relative whitespace-nowrap">{t(entry.labelKey)}</span>
            </button>
          )
        })}
      </nav>

      <div className="ml-auto flex shrink-0 items-center gap-1">
        <Button
          variant="ghost"
          size="sm"
          onClick={onCommand}
          className="gap-2 text-dim"
          aria-label={t('command')}
        >
          <Search size={14} />
          <span className="hidden xl:inline">{t('search')}</span>
          <kbd className="mono hidden rounded border border-line-2 bg-black/25 px-1.5 py-0.5 text-[9px] text-dim-2 xl:inline">
            ⌘K
          </kbd>
        </Button>
        <Button variant="ghost" size="sm" onClick={toggle} className="mono text-[10px] text-dim" aria-label={t('language')}>
          {t('language')}
        </Button>
        <Tooltip content={t('github')}>
          <a
            href="https://github.com/Tygors/nonverbal-lab"
            target="_blank"
            rel="noopener noreferrer"
            aria-label={t('github')}
            className="inline-flex h-8 w-8 items-center justify-center rounded-lg text-dim transition-colors hover:bg-white/[.05] hover:text-fg"
          >
            <GithubMark size={15} />
          </a>
        </Tooltip>
        <Tooltip content={t('helpTitle')}>
          <Button variant="ghost" size="iconSm" onClick={onHelp} aria-label={t('helpTitle')} className="hidden sm:inline-flex">
            <CircleHelp size={15} />
          </Button>
        </Tooltip>
      </div>
    </header>
  )
}
