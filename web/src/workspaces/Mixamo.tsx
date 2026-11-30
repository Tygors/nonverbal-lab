import { useMemo } from 'react'
import { useI18n } from '@/i18n/I18nProvider'
import { Workbench } from '@/components/Workbench'
import { clip30, media } from '@/data/media'
import type { Catalog } from '@/data/schemas'
import type { FilterGroup, WorkbenchItem } from '@/components/workbench/types'
import { useWorkspaceUrl } from './useWorkspaceUrl'

export function MixamoWorkspace({ catalog }: { catalog: Catalog }) {
  const { t, lang, pick } = useI18n()
  const { item, mode, value, select, setMode, setFilters, clear } = useWorkspaceUrl('mixamo')
  const group = value('group')

  const all = useMemo(() => catalog.mixamo.items.filter((entry) => entry.show), [catalog.mixamo.items])
  const filtered = useMemo(
    () => all.filter((entry) => group === 'all' || entry.group === group),
    [all, group],
  )
  const groupMap = useMemo(
    () => new Map(catalog.mixamo.groups.map((entry) => [entry.key, lang === 'zh' ? entry.zh : entry.en])),
    [catalog.mixamo.groups, lang],
  )

  const toItem = useMemo(
    () =>
      (move: (typeof all)[number]): WorkbenchItem => {
        const models = catalog.mixamo.models.map((model) => ({
          key: model.key,
          name: model.name ?? model.key,
          supported: Boolean(move.rendered[model.key]),
          clip: media.mixamoClip(model.key, move.slug),
          still: media.mixamoStill(model.key, move.slug),
          note: move.rendered[model.key] ? undefined : t('notRendered'),
        }))
        return {
          id: move.slug,
          title: pick(move, 'label'),
          subtitle: `${groupMap.get(move.group) ?? move.group} · ${move.nativeDuration.toFixed(1)}s ${t('native')}`,
          source: 'Mixamo',
          tags: [groupMap.get(move.group) ?? move.group],
          thumbnail: media.mixamoStill('avaturn', move.slug),
          badge: '3s · 30fps',
          models,
          details: {
            definition: pick(move, 'definition'),
            note: move.seated ? t('seatedNote') : undefined,
            fields: [
              { label: t('group'), value: groupMap.get(move.group) ?? move.group },
              { label: t('fps'), value: '30 fps' },
              { label: t('frames'), value: String(move.frames) },
              { label: t('native'), value: `${move.nativeDuration.toFixed(1)} s / ${move.nativeFrames} f` },
              { label: t('excerpt'), value: `${move.duration.toFixed(1)} s` },
            ],
          },
        }
      },
    [catalog.mixamo.models, groupMap, pick, t],
  )

  const items = useMemo(() => filtered.map(toItem), [filtered, toItem])
  const selected = useMemo(() => all.find((entry) => entry.slug === item) ?? null, [all, item])
  const selectedItem = useMemo(() => (selected ? toItem(selected) : null), [selected, toItem])

  const groupCounts = useMemo(
    () => new Map(catalog.mixamo.groups.map((entry) => [entry.key, all.filter((move) => move.group === entry.key).length])),
    [all, catalog.mixamo.groups],
  )

  const filters: FilterGroup[] = [
    {
      key: 'group',
      label: t('filterGroup'),
      value: group,
      onChange: (next) => setFilters({ group: next === 'all' ? null : next }),
      options: [
        { value: 'all', label: t('all'), count: all.length },
        ...catalog.mixamo.groups.map((entry) => ({
          value: entry.key,
          label: lang === 'zh' ? entry.zh : entry.en,
          count: groupCounts.get(entry.key) ?? 0,
        })),
      ],
    },
  ]

  return (
    <Workbench
      kicker={t('mixamoKicker')}
      title={t('mixamoTitle')}
      subtitle={t('mixamoSub')}
      items={items}
      selectedId={item}
      selectedItem={selectedItem}
      onSelect={select}
      filters={filters}
      mode={mode}
      onModeChange={setMode}
      descriptor={clip30}
      total={all.length}
      onClear={() => clear(['group'])}
    />
  )
}
