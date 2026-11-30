import { useI18n } from '@/i18n/I18nProvider'
import { Dialog, DialogContent } from '@/components/ui/Dialog'

export function CompareDialog({
  title,
  src,
  open,
  onOpenChange,
}: {
  title: string
  src: string
  open: boolean
  onOpenChange: (open: boolean) => void
}) {
  const { t } = useI18n()
  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent title={title} description={t('compareReel')} wide>
        <video
          src={src}
          className="mx-auto block w-full rounded-xl border border-line bg-black"
          autoPlay
          loop
          muted
          playsInline
          controls
        />
      </DialogContent>
    </Dialog>
  )
}
