import { useMemo } from 'react'
import { useI18n } from '@/i18n/I18nProvider'
import { Workbench } from '@/components/Workbench'
import { clip24, media } from '@/data/media'
import type { Catalog } from '@/data/schemas'
import type { FilterGroup, WorkbenchItem } from '@/components/workbench/types'
import { useWorkspaceUrl } from './useWorkspaceUrl'

export function AuMovesWorkspace({ catalog }: { catalog: Catalog }) {
  const { t, lang, pick } = useI18n()
  const { item, mode, value, select, setMode, setFilters, clear } = useWorkspaceUrl('au-moves')
  const emotion = value('emotion')
  const movement = value('movement')

  const all = useMemo(() => catalog.combosMoves.items.filter((entry) => entry.show), [catalog.combosMoves.items])
  const byMovement = useMemo(
    () => all.filter((entry) => movement === 'all' || entry.moveSlug === movement),
    [all, movement],
  )
  const filtered = useMemo(
    () => byMovement.filter((entry) => emotion === 'all' || entry.emotion === emotion),
    [byMovement, emotion],
  )

  const emotionMap = useMemo(
    () =>
      new Map(
        catalog.combosMoves.emotions.map((entry) => [entry.key, lang === 'zh' ? entry.zh : entry.en]),
      ),
    [catalog.combosMoves.emotions, lang],
  )
  const movementMap = useMemo(
    () =>
      new Map(
        catalog.combosMoves.movements.map((entry) => [entry.key, lang === 'zh' ? entry.zh : entry.en]),
      ),
    [catalog.combosMoves.movements, lang],
  )

  const toItem = useMemo(
    () =>
      (pair: (typeof all)[number]): WorkbenchItem => ({
        id: pair.slug,
        title: pick(pair, 'label'),
        subtitle: `${emotionMap.get(pair.emotion) ?? pair.emotion} · ${movementMap.get(pair.moveSlug) ?? pair.moveSlug}`,
        source: pick(pair, 'source'),
        tags: [pair.auCombo, movementMap.get(pair.moveSlug) ?? pair.moveSlug],
        thumbnail: media.comboStill('avaturn', pair.moveSlug, pair.auSlug),
        badge: '24fps',
        models: catalog.combosMoves.models.map((model) => ({
          key: model.key,
          name: model.name ?? model.key,
          supported: Boolean(pair.support[model.key]) && pair.rendered[model.key] !== false,
          clip: media.comboClip(model.key, pair.moveSlug, pair.auSlug),
          still: media.comboStill(model.key, pair.moveSlug, pair.auSlug),
          note: pair.rendered[model.key] === false ? t('notRendered') : undefined,
        })),
        details: {
          definition: pick(pair, 'definition'),
          fields: [
            { label: 'AU', value: pair.auCombo },
            { label: t('movement'), value: movementMap.get(pair.moveSlug) ?? pair.moveSlug },
            { label: t('emotion'), value: emotionMap.get(pair.emotion) ?? pair.emotion },
            { label: t('source'), value: pick(pair, 'source') },
            { label: t('fps'), value: '24 fps' },
            { label: t('frames'), value: '24' },
          ],
        },
      }),
    [catalog.combosMoves.models, emotionMap, movementMap, pick, t],
  )

  const items = useMemo(() => filtered.map(toItem), [filtered, toItem])
  const selected = useMemo(() => all.find((pair) => pair.slug === item) ?? null, [all, item])
  const selectedItem = useMemo(() => (selected ? toItem(selected) : null), [selected, toItem])

  const emotionCounts = useMemo(() => {
    const base = all.filter((entry) => movement === 'all' || entry.moveSlug === movement)
    return new Map(
      catalog.combosMoves.emotions.map((entry) => [
        entry.key,
        base.filter((pair) => pair.emotion === entry.key).length,
      ]),
    )
  }, [all, catalog.combosMoves.emotions, movement])

  const movementCounts = useMemo(() => {
    const base = all.filter((entry) => emotion === 'all' || entry.emotion === emotion)
    return new Map(
      catalog.combosMoves.movements.map((entry) => [
        entry.key,
        base.filter((pair) => pair.moveSlug === entry.key).length,
      ]),
    )
  }, [all, catalog.combosMoves.movements, emotion])

  const filters: FilterGroup[] = [
    {
      key: 'emotion',
      label: t('filterEmotion'),
      value: emotion,
      onChange: (next) => setFilters({ emotion: next === 'all' ? null : next }),
      options: [
        { value: 'all', label: t('all'), count: byMovement.length },
        ...catalog.combosMoves.emotions.map((entry) => ({
          value: entry.key,
          label: lang === 'zh' ? entry.zh : entry.en,
          count: emotionCounts.get(entry.key) ?? 0,
        })),
      ],
    },
    {
      key: 'movement',
      label: t('filterMovement'),
      value: movement,
      onChange: (next) => setFilters({ movement: next === 'all' ? null : next }),
      options: [
        {
          value: 'all',
          label: t('all'),
          count: all.filter((entry) => emotion === 'all' || entry.emotion === emotion).length,
        },
        ...catalog.combosMoves.movements.map((entry) => ({
          value: entry.key,
          label: lang === 'zh' ? entry.zh : entry.en,
          count: movementCounts.get(entry.key) ?? 0,
        })),
      ],
    },
  ]

  return (
    <Workbench
      kicker={t('auMovesKicker')}
      title={t('auMovesTitle')}
      subtitle={t('auMovesSub')}
      items={items}
      selectedId={item}
      selectedItem={selectedItem}
      onSelect={select}
      filters={filters}
      mode={mode}
      onModeChange={setMode}
      descriptor={clip24}
      total={all.length}
      onClear={() => clear(['emotion', 'movement'])}
    />
  )
}
