import { Link2, ListTree } from 'lucide-react'
import { useI18n } from '@/i18n/I18nProvider'
import { Badge } from '@/components/ui/Badge'
import { Button } from '@/components/ui/Button'
import type { WorkbenchItem } from './workbench/types'

export function DetailsPanel({ item, onShare }: { item: WorkbenchItem; onShare?: () => void }) {
  const { t } = useI18n()
  return (
    <aside className="panel flex h-fit flex-col gap-4 p-4">
      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0">
          <p className="text-[10px] uppercase tracking-[0.14em] text-dim-2">{t('notes')}</p>
          <p className="mt-1 text-[13px] font-medium text-fg">{item.title}</p>
          {item.subtitle ? <p className="mt-0.5 text-[11px] text-dim">{item.subtitle}</p> : null}
        </div>
        {onShare ? (
          <Button variant="ghost" size="iconSm" onClick={onShare} aria-label={t('share')}>
            <Link2 size={13} />
          </Button>
        ) : null}
      </div>

      <div className="flex flex-wrap gap-1.5">
        {item.tags.map((tag) => (
          <Badge key={tag} tone="neutral">
            {tag}
          </Badge>
        ))}
        {item.source ? <Badge tone="accent">{item.source}</Badge> : null}
      </div>

      {item.details.definition ? (
        <div>
          <p className="text-[10px] uppercase tracking-[0.14em] text-dim-2">{t('definition')}</p>
          <p className="mt-1.5 text-[11px] leading-relaxed text-[#aab4c4]">{item.details.definition}</p>
        </div>
      ) : null}

      {item.details.note ? (
        <p className="rounded-lg border border-line bg-black/20 px-3 py-2 text-[10px] leading-relaxed text-dim">
          {item.details.note}
        </p>
      ) : null}

      {item.details.fields?.length ? (
        <dl className="grid gap-2">
          {item.details.fields.map((field) => (
            <div key={`${field.label}-${field.value}`} className="flex items-baseline justify-between gap-3 border-b border-line/70 pb-1.5 last:border-0">
              <dt className="text-[10px] text-dim-2">{field.label}</dt>
              <dd className="mono text-right text-[10px] text-[#c8d0de]">{field.value}</dd>
            </div>
          ))}
        </dl>
      ) : null}

      {item.details.keys?.length ? (
        <div>
          <p className="flex items-center gap-1.5 text-[10px] uppercase tracking-[0.14em] text-dim-2">
            <ListTree size={11} /> {t('auKeys')}
          </p>
          <div className="mt-2 flex flex-wrap gap-1">
            {item.details.keys.map((key) => (
              <span
                key={key.name}
                className="mono rounded-md border border-line-2 bg-white/[.03] px-1.5 py-1 text-[9px] text-[#aeb8c8]"
              >
                {key.name}
                <span className="ml-1 text-dim-2">{key.value.toFixed(1)}</span>
              </span>
            ))}
          </div>
        </div>
      ) : null}
    </aside>
  )
}
