import { useI18n } from '@/i18n/I18nProvider'
import { PlayerProvider } from '@/player/PlayerProvider'
import { Transport } from '@/player/Transport'
import type { ClipDescriptor } from '@/data/media'
import { Dialog, DialogContent } from '@/components/ui/Dialog'
import { ModelCard } from './ModelCard'
import type { WorkbenchItem } from './workbench/types'

export function FocusDialog({
  item,
  open,
  onOpenChange,
  mode,
  descriptor,
}: {
  item: WorkbenchItem
  open: boolean
  onOpenChange: (open: boolean) => void
  mode: 'video' | 'still'
  descriptor: ClipDescriptor
}) {
  const { t } = useI18n()
  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent
        wide
        title={item.title}
        description={item.subtitle}
        className="bg-[#07090d]"
      >
        <PlayerProvider descriptor={descriptor} mode={mode} resetKey={item.id}>
          <div
            className={
              item.models.length === 2
                ? 'grid grid-cols-1 gap-3 sm:grid-cols-2'
                : 'grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3'
            }
          >
            {item.models.map((model) => (
              <ModelCard key={model.key} model={model} mode={mode} badge={item.badge} />
            ))}
          </div>
          {mode === 'video' ? (
            <div className="mt-4">
              <Transport />
            </div>
          ) : (
            <p className="mt-4 text-center text-[10px] text-dim-2">{t('still')}</p>
          )}
        </PlayerProvider>
      </DialogContent>
    </Dialog>
  )
}
