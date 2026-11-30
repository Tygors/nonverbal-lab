import { useI18n } from '@/i18n/I18nProvider'
import { Dialog, DialogContent } from '@/components/ui/Dialog'
import { Kbd } from '@/components/ui/Kbd'

export function HelpDialog({
  open,
  onOpenChange,
}: {
  open: boolean
  onOpenChange: (open: boolean) => void
}) {
  const { t } = useI18n()
  const rows: [string, string][] = [
    [t('shortcutPlay'), 'Space'],
    [t('shortcutStep'), '← / →'],
    [t('shortcutRestart'), 'R'],
    [t('shortcutLoop'), 'L'],
    [t('shortcutSearch'), '/'],
    [t('shortcutPalette'), '⌘ / Ctrl + K'],
    [t('shortcutViews'), '1 – 6'],
  ]
  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent title={t('helpTitle')} description={t('shortcutHint')}>
        <div className="grid gap-1.5">
          {rows.map(([label, keys]) => (
            <div
              key={label}
              className="flex items-center justify-between gap-4 rounded-lg border border-line/70 bg-white/[.02] px-3 py-2"
            >
              <span className="text-[11px] text-[#c2cad8]">{label}</span>
              <Kbd>{keys}</Kbd>
            </div>
          ))}
        </div>
        <p className="mt-4 text-[10px] leading-relaxed text-dim-2">
          {t('footerNote')}
        </p>
      </DialogContent>
    </Dialog>
  )
}
