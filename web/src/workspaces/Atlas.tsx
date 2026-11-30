import { useMemo } from 'react'
import { useI18n } from '@/i18n/I18nProvider'
import { Workbench } from '@/components/Workbench'
import { clip24, media } from '@/data/media'
import type { Catalog } from '@/data/schemas'
import type { FilterGroup, WorkbenchItem } from '@/components/workbench/types'
import { useWorkspaceUrl } from './useWorkspaceUrl'

export function AtlasWorkspace({ catalog }: { catalog: Catalog }) {
  const { t, lang, pick } = useI18n()
  const { item, mode, value, select, setMode, setFilters, clear } = useWorkspaceUrl('atlas')
  const emotion = value('emotion')
  const source = value('source')
  const combos = catalog.combos.combos

  const all = useMemo(() => combos.filter((combo) => combo.rendered), [combos])
  const bySource = useMemo(
    () => all.filter((combo) => source === 'all' || combo.source === source),
    [all, source],
  )
  const filtered = useMemo(
    () => bySource.filter((combo) => emotion === 'all' || combo.emotion === emotion),
    [bySource, emotion],
  )

  const toItem = useMemo(
    () =>
      (combo: (typeof all)[number]): WorkbenchItem => ({
        id: combo.slug,
        title: combo.combo,
        subtitle: `${pick(combo, 'source')} · ${pick(combo, 'emotion')}`,
        source: pick(combo, 'source'),
        tags: [pick(combo, 'emotion')],
        thumbnail: media.atlasStill('avaturn', combo.emotion, combo.slug),
        badge: '24fps',
        models: catalog.combos.models.map((model) => ({
          key: model.key,
          name: model.name ?? model.key,
          supported: combo.rendered,
          clip: media.atlasClip(model.key, combo.emotion, combo.slug),
          still: media.atlasStill(model.key, combo.emotion, combo.slug),
        })),
        details: {
          note: pick(combo, 'note'),
          keys: Object.entries(combo.auKeys ?? {}).map(([name, value]) => ({ name, value })),
          fields: [
            { label: t('source'), value: pick(combo, 'source') },
            { label: t('emotion'), value: pick(combo, 'emotion') },
            { label: t('fps'), value: '24 fps' },
            { label: t('frames'), value: '24' },
            { label: t('peak'), value: '12' },
          ],
        },
      }),
    [catalog.combos.models, pick, t],
  )

  const items = useMemo(() => filtered.map(toItem), [filtered, toItem])
  const selected = useMemo(() => all.find((combo) => combo.slug === item) ?? null, [all, item])
  const selectedItem = useMemo(() => (selected ? toItem(selected) : null), [selected, toItem])

  const emotions = useMemo(
    () =>
      catalog.combos.emotions.map((emotionInfo) => ({
        info: emotionInfo,
        count: bySource.filter((combo) => combo.emotion === emotionInfo.key).length,
      })),
    [bySource, catalog.combos.emotions],
  )

  const sourceMap = useMemo(() => {
    const map = new Map<string, string>()
    for (const combo of all) map.set(combo.source, pick(combo, 'source'))
    return map
  }, [all, pick])

  const sourceCounts = useMemo(() => {
    const base = all.filter((combo) => emotion === 'all' || combo.emotion === emotion)
    return new Map(
      [...sourceMap.keys()].map((key) => [key, base.filter((combo) => combo.source === key).length]),
    )
  }, [all, emotion, sourceMap])

  const filters: FilterGroup[] = [
    {
      key: 'emotion',
      label: t('filterEmotion'),
      value: emotion,
      onChange: (next) => setFilters({ emotion: next === 'all' ? null : next }),
      options: [
        { value: 'all', label: t('all'), count: bySource.length },
        ...emotions.map(({ info, count }) => ({
          value: info.key,
          label: lang === 'zh' ? info.zh : info.en,
          count,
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
          count: all.filter((combo) => emotion === 'all' || combo.emotion === emotion).length,
        },
        ...[...sourceMap.entries()].map(([key, label]) => ({
          value: key,
          label,
          count: sourceCounts.get(key) ?? 0,
        })),
      ],
    },
  ]

  const emotionLabel =
    emotion === 'all'
      ? ''
      : (() => {
          const found = catalog.combos.emotions.find((info) => info.key === emotion)
          return found ? (lang === 'zh' ? found.zh : found.en) : emotion
        })()
  const compare =
    emotion !== 'all'
      ? { label: `${emotionLabel} · ${t('compareReel')}`, src: media.compare(emotion) }
      : null

  return (
    <Workbench
      kicker={t('atlasKicker')}
      title={t('atlasTitle')}
      subtitle={t('atlasSub')}
      items={items}
      selectedId={item}
      selectedItem={selectedItem}
      onSelect={select}
      filters={filters}
      mode={mode}
      onModeChange={setMode}
      descriptor={clip24}
      total={all.length}
      onClear={() => {
        clear(['emotion', 'source'])
      }}
      compare={compare}
    />
  )
}
