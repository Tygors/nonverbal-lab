import { Maximize2, Pause, Play, ScanFace } from 'lucide-react'
import { useCallback, useEffect, useRef, useState } from 'react'
import { useI18n } from '@/i18n/I18nProvider'
import { usePlayer } from '@/player/PlayerProvider'
import { cn } from '@/lib/utils'
import type { WorkbenchModel } from './workbench/types'

const tones: Record<string, { dot: string; text: string }> = {
  facecap: { dot: 'bg-[#a7aebb]', text: 'text-[#a7aebb]' },
  avaturn: { dot: 'bg-amber', text: 'text-amber' },
  avatarsdk: { dot: 'bg-accent', text: 'text-accent' },
}

export function ModelCard({
  model,
  mode,
  badge,
  onFocus,
}: {
  model: WorkbenchModel
  mode: 'video' | 'still'
  badge?: string
  onFocus?: () => void
}) {
  const { t } = useI18n()
  const { register, playing, toggle } = usePlayer()
  const wrapRef = useRef<HTMLDivElement>(null)
  const videoRef = useRef<HTMLVideoElement | null>(null)
  const [visible, setVisible] = useState(false)
  const [ready, setReady] = useState(false)
  const [failed, setFailed] = useState(false)

  const setVideo = useCallback(
    (element: HTMLVideoElement | null) => {
      videoRef.current = element
      register(model.key, element)
    },
    [model.key, register],
  )

  useEffect(() => {
    const node = wrapRef.current
    if (!node) return
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries[0]?.isIntersecting) {
          setVisible(true)
          observer.disconnect()
        }
      },
      { rootMargin: '700px' },
    )
    observer.observe(node)
    return () => observer.disconnect()
  }, [])

  useEffect(() => {
    const video = videoRef.current
    if (!video || !model.clip || mode !== 'video' || !visible) return
    if (video.getAttribute('src') !== model.clip) {
      setReady(false)
      setFailed(false)
      video.setAttribute('src', model.clip)
      video.load()
    }
  }, [mode, model.clip, visible])

  const tone = tones[model.key] ?? tones.facecap
  const supported = model.supported && Boolean(model.clip || model.still)

  return (
    <div
      ref={wrapRef}
      data-testid={`model-card-${model.key}`}
      className={cn(
        'group overflow-hidden rounded-xl border bg-black/30 transition-colors',
        supported ? 'border-line-2 hover:border-line-3' : 'border-dashed border-line-2',
      )}
    >
      <div className="flex h-8 items-center justify-between gap-2 border-b border-line px-2.5">
        <span className="inline-flex min-w-0 items-center gap-1.5">
          <span className={cn('h-1.5 w-1.5 shrink-0 rounded-full', tone.dot)} />
          <span className={cn('truncate text-[10px] font-medium', tone.text)}>{model.name}</span>
        </span>
        <span className="mono shrink-0 text-[9px] uppercase tracking-wide text-dim-2">
          {badge ?? (mode === 'video' ? '1s · 24' : t('still'))}
        </span>
      </div>

      {supported ? (
        <div className="relative">
          {mode === 'video' && model.clip ? (
            <>
              <video
                ref={setVideo}
                data-testid={`video-${model.key}`}
                className="block aspect-[600/734] w-full cursor-pointer bg-black object-cover"
                poster={model.still}
                muted
                playsInline
                preload="none"
                onLoadedData={() => setReady(true)}
                onError={() => setFailed(true)}
                onClick={toggle}
              />
              {!ready && !failed && model.still ? (
                <img
                  src={model.still}
                  alt=""
                  className="pointer-events-none absolute inset-0 aspect-[600/734] w-full object-cover opacity-80"
                />
              ) : null}
              {failed ? (
                <div className="absolute inset-0 flex items-center justify-center bg-black/60 px-4 text-center text-[11px] text-dim">
                  {t('noMedia')}
                </div>
              ) : null}
              <button
                type="button"
                aria-label={playing ? t('pause') : t('play')}
                onClick={(event) => {
                  event.stopPropagation()
                  toggle()
                }}
                className={cn(
                  'absolute bottom-2 left-2 flex h-7 w-7 items-center justify-center rounded-full border border-white/15 bg-black/55 text-white backdrop-blur transition-opacity',
                  playing ? 'opacity-0 group-hover:opacity-100' : 'opacity-100',
                )}
              >
                {playing ? <Pause size={12} /> : <Play size={12} className="translate-x-[1px]" />}
              </button>
            </>
          ) : (
            <button
              type="button"
              className="block w-full"
              onClick={() => (mode === 'still' ? onFocus?.() : toggle())}
            >
              <img
                src={model.still}
                alt={`${model.name} still`}
                loading="lazy"
                className="block aspect-[600/734] w-full bg-black object-cover"
              />
            </button>
          )}

          {onFocus ? (
            <button
              type="button"
              aria-label={t('focus')}
              onClick={(event) => {
                event.stopPropagation()
                onFocus()
              }}
              className="absolute right-2 top-2 flex h-7 w-7 items-center justify-center rounded-full border border-white/15 bg-black/55 text-white opacity-0 backdrop-blur transition-opacity group-hover:opacity-100 focus-visible:opacity-100"
            >
              <Maximize2 size={12} />
            </button>
          ) : null}
        </div>
      ) : (
        <div className="flex aspect-[600/734] flex-col items-center justify-center gap-2 px-4 text-center">
          <ScanFace size={22} className="text-dim-2" />
          <p className="text-[10px] leading-snug text-dim-2">{model.note ?? t('noBody')}</p>
        </div>
      )}
    </div>
  )
}
