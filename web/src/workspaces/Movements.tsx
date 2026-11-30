import { useMemo } from 'react'
import { useI18n } from '@/i18n/I18nProvider'
import { Workbench } from '@/components/Workbench'
import { clip24, media } from '@/data/media'
import type { Catalog } from '@/data/schemas'
import type { FilterGroup, WorkbenchItem } from '@/components/workbench/types'
import { useWorkspaceUrl } from './useWorkspaceUrl'

export function MovementsWorkspace({ catalog }: { catalog: Catalog }) {
  const { t, lang, pick } = useI18n()
  const { item, mode, value, select, setMode, setFilters, clear } = useWorkspaceUrl('movements')
  const group = value('group')
  const source = value('source')

  const all = useMemo(() => catalog.movements.items.filter((move) => move.show), [catalog.movements.items])
  const bySource = useMemo(
    () => all.filter((move) => source === 'all' || move.source === source),
    [all, source],
  )
  const filtered = useMemo(
    () => bySource.filter((move) => group === 'all' || move.group === group),
    [bySource, group],
  )

  const groupMap = useMemo(
    () => new Map(catalog.movements.groups.map((entry) => [entry.key, lang === 'zh' ? entry.zh : entry.en])),
    [catalog.movements.groups, lang],
  )
  const sourceMap = useMemo(
    () => new Map(catalog.movements.sources.map((entry) => [entry.key, lang === 'zh' ? entry.zh : entry.en])),
    [catalog.movements.sources, lang],
  )

  const toItem = useMemo(
    () =>
      (move: (typeof all)[number]): WorkbenchItem => {
        const models = catalog.movements.models.map((model) => {
          const supported = Boolean(move.support[model.key])
          const rendered = move.rendered[model.key] !== false
          return {
            key: model.key,
            name: lang === 'zh' ? (model.zh ?? model.key) : (model.en ?? model.key),
            supported: supported && rendered,
            clip: media.moveClip(model.key, move.group, move.slug),
            still: media.moveStill(model.key, move.group, move.slug),
            note: !supported ? (model.body === false ? t('noBody') : t('notRendered')) : undefined,
          }
        })
        const thumbModel = move.support.facecap ? 'facecap' : 'avaturn'
        return {
          id: move.slug,
          title: pick(move, 'label'),
          subtitle: `${groupMap.get(move.group) ?? move.group} · ${sourceMap.get(move.source) ?? move.source}`,
          source: sourceMap.get(move.source) ?? move.source,
          tags: [groupMap.get(move.group) ?? move.group, '1s'],
          thumbnail: media.moveStill(thumbModel, move.group, move.slug),
          badge: '24fps',
          models,
          details: {
            definition: pick(move, 'definition'),
            fields: [
              { label: t('group'), value: groupMap.get(move.group) ?? move.group },
              { label: t('source'), value: sourceMap.get(move.source) ?? move.source },
              { label: t('fps'), value: '24 fps' },
              { label: t('peak'), value: String(move.peakFrame) },
              {
                label: t('support'),
                value: models
                  .filter((model) => model.supported)
                  .map((model) => model.name)
                  .join(' · '),
              },
            ],
          },
        }
      },
    [catalog.movements.models, groupMap, lang, pick, sourceMap, t],
  )

  const items = useMemo(() => filtered.map(toItem), [filtered, toItem])
  const selected = useMemo(() => all.find((move) => move.slug === item) ?? null, [all, item])
  const selectedItem = useMemo(() => (selected ? toItem(selected) : null), [selected, toItem])

  const groupCounts = useMemo(() => {
    const base = all.filter((move) => source === 'all' || move.source === source)
    return new Map(
      catalog.movements.groups.map((entry) => [
        entry.key,
        base.filter((move) => move.group === entry.key).length,
      ]),
    )
  }, [all, catalog.movements.groups, source])

  const sourceCounts = useMemo(() => {
    const base = all.filter((move) => group === 'all' || move.group === group)
    return new Map(
      catalog.movements.sources.map((entry) => [
        entry.key,
        base.filter((move) => move.source === entry.key).length,
      ]),
    )
  }, [all, catalog.movements.sources, group])

  const filters: FilterGroup[] = [
    {
      key: 'group',
      label: t('filterGroup'),
      value: group,
      onChange: (next) => setFilters({ group: next === 'all' ? null : next }),
      options: [
        { value: 'all', label: t('all'), count: bySource.length },
        ...catalog.movements.groups.map((entry) => ({
          value: entry.key,
          label: lang === 'zh' ? entry.zh : entry.en,
          count: groupCounts.get(entry.key) ?? 0,
        })),
      ],
    },
    {
      key: 'source',
      label: t('filterSource'),
      value: source,
      onChange: (next) => setFilters({ source: next === 'all' ? null : next }),
      options: [
        {
          value: 'all',
          label: t('all'),
          count: all.filter((move) => group === 'all' || move.group === group).length,
        },
        ...catalog.movements.sources.map((entry) => ({
          value: entry.key,
          label: lang === 'zh' ? entry.zh : entry.en,
          count: sourceCounts.get(entry.key) ?? 0,
        })),
      ],
    },
  ]

  return (
    <Workbench
      kicker={t('movementsKicker')}
      title={t('movementsTitle')}
      subtitle={t('movementsSub')}
      items={items}
      selectedId={item}
      selectedItem={selectedItem}
      onSelect={select}
      filters={filters}
      mode={mode}
      onModeChange={setMode}
      descriptor={clip24}
      total={all.length}
      onClear={() => clear(['group', 'source'])}
    />
  )
}
