import { Loader2, Orbit, RotateCcw, Sparkles, Zap } from 'lucide-react'
import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { useI18n } from '@/i18n/I18nProvider'
import { useUrl } from '@/state/urlState'
import { createViewer, type LiveCombo, type LiveModelKey, type LivePose, type Viewer } from '@/live/viewer'
import type { Catalog } from '@/data/schemas'
import { Badge } from '@/components/ui/Badge'
import { Button } from '@/components/ui/Button'
import { Segmented } from '@/components/ui/Segmented'
import { Slider } from '@/components/ui/Slider'
import { cn } from '@/lib/utils'

const MODELS: { key: LiveModelKey; label: string }[] = [
  { key: 'facecap', label: 'facecap' },
  { key: 'avaturn', label: 'Avaturn' },
  { key: 'avatarsdk', label: 'AvatarSDK' },
]

const POSES = [
  { key: 'headYaw', labelKey: 'liveYaw', min: -35, max: 35 },
  { key: 'headPitch', labelKey: 'livePitch', min: -25, max: 25 },
  { key: 'gazeYaw', labelKey: 'liveYaw', min: -22, max: 22 },
  { key: 'gazePitch', labelKey: 'livePitch', min: -18, max: 18 },
] as const

type PoseKey = (typeof POSES)[number]['key']

function modelFrom(value: string | null): LiveModelKey {
  return value === 'avaturn' || value === 'avatarsdk' ? value : 'facecap'
}

function numberParam(value: string | null, fallback: number) {
  if (value == null) return fallback
  const number = Number(value)
  return Number.isFinite(number) ? number : fallback
}

const emptyPose: LivePose = { headYaw: 0, headPitch: 0, gazeYaw: 0, gazePitch: 0 }

export function LiveWorkspace({ catalog }: { catalog: Catalog }) {
  const { t, lang } = useI18n()
  const { params, update } = useUrl()
  const canvasRef = useRef<HTMLCanvasElement>(null)
  const viewerRef = useRef<Viewer | null>(null)
  const [status, setStatus] = useState<'loading' | 'ready' | 'error'>('loading')
  const [progress, setProgress] = useState(0)
  const [model, setModel] = useState<LiveModelKey>(() => modelFrom(params.get('model')))
  const [comboSlug, setComboSlug] = useState<string | undefined>(() => params.get('item') ?? params.get('combo') ?? undefined)
  const [intensity, setIntensity] = useState(() => Math.max(0, Math.min(1, numberParam(params.get('intensity'), 0.7))))
  const [pose, setPose] = useState<LivePose>(() => ({
    headYaw: numberParam(params.get('headYaw'), 0),
    headPitch: numberParam(params.get('headPitch'), 0),
    gazeYaw: numberParam(params.get('gazeYaw'), 0),
    gazePitch: numberParam(params.get('gazePitch'), 0),
  }))
  const [pulsing, setPulsing] = useState(false)

  const combos = useMemo(() => catalog.combos.combos.filter((combo) => combo.rendered), [catalog.combos.combos])
  const combo = useMemo(
    () => combos.find((entry) => entry.slug === comboSlug) ?? combos[0] ?? null,
    [comboSlug, combos],
  )

  const comboRef = useRef<LiveCombo | null>(combo)
  const intensityRef = useRef(intensity)
  const poseRef = useRef(pose)
  useEffect(() => {
    comboRef.current = combo
  }, [combo])
  useEffect(() => {
    intensityRef.current = intensity
  }, [intensity])
  useEffect(() => {
    poseRef.current = pose
  }, [pose])

  useEffect(() => {
    const target = params.get('item') ?? params.get('combo')
    const nextModel = modelFrom(params.get('model'))
    setModel(nextModel)
    if (target) setComboSlug(target)
    const nextIntensity = Math.max(0, Math.min(1, numberParam(params.get('intensity'), 0.7)))
    setIntensity(nextIntensity)
    setPose({
      headYaw: numberParam(params.get('headYaw'), 0),
      headPitch: numberParam(params.get('headPitch'), 0),
      gazeYaw: numberParam(params.get('gazeYaw'), 0),
      gazePitch: numberParam(params.get('gazePitch'), 0),
    })
  }, [params])

  useEffect(() => {
    if (!canvasRef.current) return
    let viewer: Viewer
    try {
      viewer = createViewer({
        canvas: canvasRef.current,
        onProgress: (percent) => setProgress(percent),
      })
    } catch (error) {
      console.error(error)
      setStatus('error')
      return
    }
    viewerRef.current = viewer
    return () => {
      viewer.dispose()
      viewerRef.current = null
    }
  }, [])

  useEffect(() => {
    const viewer = viewerRef.current
    if (!viewer) return
    let alive = true
    setStatus('loading')
    setProgress(0)
    viewer
      .loadModel(model)
      .then(() => {
        if (!alive) return
        viewer.setCombo(comboRef.current)
        viewer.setIntensity(intensityRef.current)
        viewer.setPose(poseRef.current)
        setStatus('ready')
      })
      .catch((error) => {
        console.error(error)
        if (alive) setStatus('error')
      })
    return () => {
      alive = false
    }
  }, [model])

  useEffect(() => {
    viewerRef.current?.setCombo(combo)
  }, [combo])
  useEffect(() => {
    viewerRef.current?.setIntensity(intensity)
  }, [intensity])
  useEffect(() => {
    viewerRef.current?.setPose(pose)
  }, [pose])

  const setPoseValue = useCallback(
    (key: PoseKey, value: number) => {
      setPose((current) => ({ ...current, [key]: value }))
      update({ [key]: value === 0 ? null : value }, { replace: true })
    },
    [update],
  )

  const pulse = () => {
    if (pulsing || status !== 'ready') return
    setPulsing(true)
    const target = intensity > 0 ? intensity : 0.7
    const start = performance.now()
    const ease = (value: number) => value * value * (3 - 2 * value)
    const step = (now: number) => {
      const progress = Math.min(1, (now - start) / 1000)
      const triangle = progress < 0.5 ? progress * 2 : (1 - progress) * 2
      const value = target * ease(triangle)
      setIntensity(value)
      viewerRef.current?.setIntensity(value)
      if (progress < 1) {
        requestAnimationFrame(step)
      } else {
        setIntensity(target)
        viewerRef.current?.setIntensity(target)
        setPulsing(false)
        update({ intensity: target.toFixed(2) }, { replace: true })
      }
    }
    requestAnimationFrame(step)
  }

  const resetPose = () => {
    setPose(emptyPose)
    viewerRef.current?.resetPose()
    update({ headYaw: null, headPitch: null, gazeYaw: null, gazePitch: null }, { replace: true })
  }

  return (
    <div className="mx-auto h-full w-full max-w-[1500px] overflow-y-auto px-4 pb-24 pt-5 sm:px-6 lg:pb-8">
      <header className="mb-4 flex flex-wrap items-start justify-between gap-3">
        <div>
          <p className="mono text-[10px] uppercase tracking-[0.18em] text-dim-2">{t('liveKicker')}</p>
          <div className="mt-1 flex flex-wrap items-baseline gap-2">
            <h1 className="text-[24px] font-semibold tracking-tight text-fg sm:text-[28px]">{t('liveTitle')}</h1>
            <Badge tone="mint">WEBGL · LIVE</Badge>
          </div>
          <p className="mt-1 max-w-[680px] text-[12px] leading-relaxed text-dim">{t('liveSub')}</p>
        </div>
        <div className="flex items-center gap-1.5">
          <Segmented
            value={model}
            onChange={(next) => {
              setModel(next)
              update({ model: next }, { replace: true })
            }}
            options={MODELS.map((entry) => ({ value: entry.key, label: entry.label }))}
            ariaLabel={t('liveModel')}
          />
        </div>
      </header>

      <div className="grid gap-4 lg:grid-cols-[minmax(0,1fr)_356px]">
        <div className="relative min-h-[380px] overflow-hidden rounded-2xl border border-line bg-[#0b0c10] shadow-[0_30px_80px_rgba(0,0,0,.35)] lg:h-[min(70dvh,760px)]">
          <canvas ref={canvasRef} className="block h-full min-h-[380px] w-full" />
          <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(600px_300px_at_50%_10%,rgba(124,155,255,.08),transparent_70%)]" />
          <div className="absolute left-3 top-3 flex items-center gap-2">
            <span className="inline-flex items-center gap-1.5 rounded-full border border-white/10 bg-black/45 px-2 py-1 text-[9px] uppercase tracking-[0.14em] text-dim backdrop-blur">
              <span className={cn('h-1.5 w-1.5 rounded-full', status === 'ready' ? 'bg-mint' : status === 'error' ? 'bg-rose' : 'bg-amber')} />
              {status === 'loading' ? `${t('liveLoading')} ${progress}%` : status === 'error' ? t('liveError') : t('liveReady')}
            </span>
          </div>
          <div className="absolute right-3 top-3 flex items-center gap-1.5 rounded-full border border-white/10 bg-black/45 px-2 py-1 text-[9px] text-dim backdrop-blur">
            <Orbit size={11} /> {t('liveHint')}
          </div>
          {status === 'loading' ? (
            <div className="pointer-events-none absolute inset-0 flex items-center justify-center">
              <div className="flex items-center gap-2 rounded-xl border border-line bg-black/60 px-3 py-2 text-[11px] text-dim backdrop-blur">
                <Loader2 size={13} className="animate-spin text-accent" /> {t('liveLoading')} {progress}%
              </div>
            </div>
          ) : null}
        </div>

        <aside className="panel flex flex-col gap-4 p-4">
          <div>
            <p className="text-[10px] uppercase tracking-[0.14em] text-dim-2">{t('liveCombo')}</p>
            <select
              value={combo?.slug ?? ''}
              onChange={(event) => {
                const next = event.target.value
                setComboSlug(next)
                update({ item: next }, { replace: true })
              }}
              className="mt-1.5 h-9 w-full rounded-xl border border-line-2 bg-black/25 px-2.5 text-[11px] text-fg outline-none focus:border-accent/50"
            >
              {catalog.combos.emotions.map((emotion) => {
                const group = combos.filter((entry) => entry.emotion === emotion.key)
                if (!group.length) return null
                return (
                  <optgroup key={emotion.key} label={lang === 'zh' ? emotion.zh : emotion.en}>
                    {group.map((entry) => (
                      <option key={entry.slug} value={entry.slug}>
                        {entry.combo} · {lang === 'zh' ? entry.sourceZh : entry.sourceEn}
                      </option>
                    ))}
                  </optgroup>
                )
              })}
            </select>
          </div>

          <div>
            <div className="flex items-center justify-between text-[10px] text-dim-2">
              <span className="uppercase tracking-[0.14em]">{t('liveIntensity')}</span>
              <span className="mono text-fg">{intensity.toFixed(2)}</span>
            </div>
            <Slider
              className="mt-2"
              min={0}
              max={100}
              step={1}
              value={[Math.round(intensity * 100)]}
              onValueChange={([value]) => {
                const next = value / 100
                setIntensity(next)
                update({ intensity: next.toFixed(2) }, { replace: true })
              }}
              aria-label={t('liveIntensity')}
            />
          </div>

          <div className="flex flex-wrap gap-1.5">
            <Button variant="secondary" size="sm" onClick={pulse} disabled={pulsing || status !== 'ready'}>
              <Zap size={13} /> {t('livePulse')}
            </Button>
            <Button
              variant="ghost"
              size="sm"
              onClick={() => {
                setIntensity(0)
                viewerRef.current?.setIntensity(0)
                update({ intensity: '0.00' }, { replace: true })
              }}
            >
              <RotateCcw size={13} /> {t('liveReset')}
            </Button>
            <Button variant="ghost" size="sm" onClick={resetPose}>
              <Sparkles size={13} /> {t('livePoseReset')}
            </Button>
          </div>

          <div className="space-y-3 border-t border-line pt-3">
            <p className="text-[10px] uppercase tracking-[0.14em] text-dim-2">{t('liveHead')}</p>
            {POSES.slice(0, 2).map((entry) => (
              <PoseSlider
                key={entry.key}
                label={t(entry.labelKey)}
                value={pose[entry.key]}
                min={entry.min}
                max={entry.max}
                onChange={(value) => setPoseValue(entry.key, value)}
              />
            ))}
            <p className="pt-1 text-[10px] uppercase tracking-[0.14em] text-dim-2">{t('liveGaze')}</p>
            {POSES.slice(2).map((entry) => (
              <PoseSlider
                key={entry.key}
                label={t(entry.labelKey)}
                value={pose[entry.key]}
                min={entry.min}
                max={entry.max}
                onChange={(value) => setPoseValue(entry.key, value)}
              />
            ))}
          </div>

          <p className="mt-auto border-t border-line pt-3 text-[10px] leading-relaxed text-dim-2">{t('liveNote')}</p>
        </aside>
      </div>
    </div>
  )
}

function PoseSlider({
  label,
  value,
  min,
  max,
  onChange,
}: {
  label: string
  value: number
  min: number
  max: number
  onChange: (value: number) => void
}) {
  return (
    <div>
      <div className="flex justify-between text-[10px] text-dim">
        <span>{label}</span>
        <span className="mono text-[#c8d0de]">{Math.round(value)}°</span>
      </div>
      <Slider
        className="mt-1.5"
        min={min}
        max={max}
        step={1}
        value={[value]}
        onValueChange={([next]) => onChange(next)}
        aria-label={label}
      />
    </div>
  )
}
