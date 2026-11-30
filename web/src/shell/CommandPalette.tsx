import { Command } from 'cmdk'
import { Clipboard, Command as CommandIcon, Languages } from 'lucide-react'
import { toast } from 'sonner'
import { useI18n } from '@/i18n/I18nProvider'
import { Dialog, DialogContent } from '@/components/ui/Dialog'
import type { Catalog } from '@/data/schemas'
import type { ViewKey } from './views'
import { VIEWS } from './views'

type Entry = {
  view: ViewKey
  id: string
  title: string
  meta: string
  value: string
}

export function CommandPalette({
  open,
  onOpenChange,
  catalog,
  onView,
  onOpenItem,
  onHelp,
}: {
  open: boolean
  onOpenChange: (open: boolean) => void
  catalog?: Catalog
  onView: (view: ViewKey) => void
  onOpenItem: (view: ViewKey, id: string) => void
  onHelp: () => void
}) {
  const { t, lang, toggle } = useI18n()

  const entries: Entry[] = []
  if (catalog) {
    for (const combo of catalog.combos.combos.filter((entry) => entry.rendered)) {
      entries.push({
        view: 'atlas',
        id: combo.slug,
        title: combo.combo,
        meta: `${combo.sourceEn} · ${combo.emotionEn}`,
        value: `atlas ${combo.combo} ${combo.sourceEn} ${combo.emotionEn} ${combo.noteEn}`,
      })
    }
    for (const move of catalog.movements.items.filter((entry) => entry.show)) {
      entries.push({
        view: 'movements',
        id: move.slug,
        title: move.labelEn,
        meta: `${move.group} · ${move.source}`,
        value: `movements ${move.labelEn} ${move.labelZh} ${move.group} ${move.source}`,
      })
    }
    for (const move of catalog.mixamo.items.filter((entry) => entry.show)) {
      entries.push({
        view: 'mixamo',
        id: move.slug,
        title: move.labelEn,
        meta: `${move.group} · Mixamo`,
        value: `mixamo ${move.labelEn} ${move.labelZh} ${move.group}`,
      })
    }
    for (const pair of catalog.combosMoves.items.filter((entry) => entry.show)) {
      entries.push({
        view: 'au-moves',
        id: pair.slug,
        title: pair.labelEn,
        meta: `${pair.emotionEn} · ${pair.moveSlug}`,
        value: `au-moves ${pair.labelEn} ${pair.labelZh} ${pair.auCombo} ${pair.emotionEn}`,
      })
    }
  }

  const close = () => onOpenChange(false)

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent title={t('command')} className="max-w-[660px] p-0" showClose>
        <div className="-m-5">
          <Command loop className="[&_[cmdk-group-heading]]:px-3 [&_[cmdk-group-heading]]:py-2">
            <div className="flex items-center gap-2 border-b border-line px-3">
              <CommandIcon size={14} className="text-dim-2" />
              <Command.Input
                autoFocus
                placeholder={t('palettePlaceholder')}
                className="h-11 w-full bg-transparent text-[12px] text-fg outline-none placeholder:text-dim-2"
              />
              <kbd className="mono rounded border border-line-2 px-1.5 py-0.5 text-[9px] text-dim-2">esc</kbd>
            </div>
            <Command.List className="max-h-[58dvh] overflow-y-auto p-2">
              <Command.Empty className="px-3 py-8 text-center text-[11px] text-dim-2">
                {t('empty')}
              </Command.Empty>

              <Command.Group heading={t('paletteViews')}>
                {VIEWS.map((entry) => {
                  const Icon = entry.icon
                  return (
                    <Command.Item
                      key={entry.key}
                      value={`view ${entry.key} ${t(entry.labelKey)}`}
                      onSelect={() => {
                        onView(entry.key)
                        close()
                      }}
                      className="flex cursor-pointer items-center gap-2 rounded-lg px-2.5 py-2 text-[11px] text-[#c8d0de] data-[selected=true]:bg-white/[.06] data-[selected=true]:text-fg"
                    >
                      <Icon size={13} className="text-dim" />
                      {t(entry.labelKey)}
                    </Command.Item>
                  )
                })}
              </Command.Group>

              <Command.Group heading={t('paletteItems')}>
                {entries.map((entry) => (
                  <Command.Item
                    key={`${entry.view}-${entry.id}`}
                    value={entry.value}
                    onSelect={() => {
                      onOpenItem(entry.view, entry.id)
                      close()
                    }}
                    className="flex cursor-pointer items-center justify-between gap-3 rounded-lg px-2.5 py-2 text-[11px] text-[#c8d0de] data-[selected=true]:bg-white/[.06] data-[selected=true]:text-fg"
                  >
                    <span className="truncate">{entry.title}</span>
                    <span className="mono shrink-0 text-[9px] text-dim-2">{entry.meta}</span>
                  </Command.Item>
                ))}
              </Command.Group>

              <Command.Group heading={t('paletteActions')}>
                <Command.Item
                  value="language toggle"
                  onSelect={() => {
                    toggle()
                    close()
                  }}
                  className="flex cursor-pointer items-center gap-2 rounded-lg px-2.5 py-2 text-[11px] text-[#c8d0de] data-[selected=true]:bg-white/[.06] data-[selected=true]:text-fg"
                >
                  <Languages size={13} className="text-dim" />
                  {t('paletteToggleLang')}
                </Command.Item>
                <Command.Item
                  value="copy link"
                  onSelect={() => {
                    navigator.clipboard
                      .writeText(window.location.href)
                      .then(() => toast.success(t('copied')))
                      .catch(() => toast.message(window.location.href))
                    close()
                  }}
                  className="flex cursor-pointer items-center gap-2 rounded-lg px-2.5 py-2 text-[11px] text-[#c8d0de] data-[selected=true]:bg-white/[.06] data-[selected=true]:text-fg"
                >
                  <Clipboard size={13} className="text-dim" />
                  {t('paletteCopy')}
                </Command.Item>
                <Command.Item
                  value="keyboard shortcuts help"
                  onSelect={() => {
                    onHelp()
                    close()
                  }}
                  className="flex cursor-pointer items-center gap-2 rounded-lg px-2.5 py-2 text-[11px] text-[#c8d0de] data-[selected=true]:bg-white/[.06] data-[selected=true]:text-fg"
                >
                  <CommandIcon size={13} className="text-dim" />
                  {t('helpTitle')}
                </Command.Item>
              </Command.Group>
            </Command.List>
          </Command>
        </div>
      </DialogContent>
    </Dialog>
  )
}
