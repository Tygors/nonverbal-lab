import { ChevronLeft, ChevronRight, Pause, Play, RefreshCw, Repeat2 } from 'lucide-react'
import { useI18n } from '@/i18n/I18nProvider'
import { Button } from '@/components/ui/Button'
import { Slider } from '@/components/ui/Slider'
import { Tooltip } from '@/components/ui/Tooltip'
import { pad2 } from '@/lib/utils'
import { usePlayer } from './PlayerProvider'

export function Transport() {
  const { t } = useI18n()
  const {
    frame,
    frames,
    fps,
    playing,
    speed,
    speedMin,
    speedMax,
    loop,
    loopDefault,
    toggle,
    seek,
    step,
    sync,
    setSpeed,
    setLoop,
  } = usePlayer()

  return (
    <div className="flex flex-wrap items-center gap-2 rounded-2xl border border-line bg-panel/80 px-2.5 py-2 backdrop-blur">
      <Tooltip content={playing ? t('pause') : t('play')}>
        <Button
          data-testid="transport-play"
          variant="primary"
          size="icon"
          onClick={toggle}
          aria-label={playing ? t('pause') : t('play')}
        >
          {playing ? <Pause size={15} /> : <Play size={15} className="translate-x-[1px]" />}
        </Button>
      </Tooltip>

      <Tooltip content={t('prevFrame')}>
        <Button
          data-testid="transport-prev"
          variant="ghost"
          size="iconSm"
          onClick={() => step(-1)}
          aria-label={t('prevFrame')}
        >
          <ChevronLeft size={16} />
        </Button>
      </Tooltip>
      <Tooltip content={t('nextFrame')}>
        <Button
          data-testid="transport-next"
          variant="ghost"
          size="iconSm"
          onClick={() => step(1)}
          aria-label={t('nextFrame')}
        >
          <ChevronRight size={16} />
        </Button>
      </Tooltip>

      <div data-testid="transport-time" className="mono min-w-[82px] text-center text-[10px] text-dim">
        {pad2(frame)} / {pad2(frames)} · {(frame / fps).toFixed(2)}s
      </div>

      <Slider
        className="min-w-[120px] flex-1"
        aria-label={t('timeline')}
        min={0}
        max={frames - 1}
        step={1}
        value={[frame]}
        onValueChange={([value]) => seek(value)}
      />

      <div className="flex items-center gap-2 rounded-lg border border-line-2 bg-black/20 px-2 py-1">
        <span className="text-[10px] text-dim">{t('speed')}</span>
        <Slider
          className="w-[76px]"
          aria-label={t('speed')}
          min={speedMin * 100}
          max={speedMax * 100}
          step={5}
          value={[Math.round(speed * 100)]}
          onValueChange={([value]) => setSpeed(value / 100)}
        />
        <span className="mono w-10 text-right text-[10px] text-dim">{speed.toFixed(2)}×</span>
      </div>

      <Tooltip content={t('loop')}>
        <Button
          data-testid="transport-loop"
          variant={loop ? 'subtle' : 'ghost'}
          size="iconSm"
          onClick={() => setLoop(!loop)}
          aria-label={t('loop')}
          aria-pressed={loop}
        >
          <Repeat2 size={14} className={loop ? 'text-accent-2' : ''} />
        </Button>
      </Tooltip>

      <Tooltip content={loopDefault ? t('sync') : t('replay')}>
        <Button
          data-testid="transport-sync"
          variant="ghost"
          size="sm"
          onClick={sync}
          className="gap-1.5"
        >
          <RefreshCw size={13} />
          <span className="hidden sm:inline">{loopDefault ? t('sync') : t('replay')}</span>
        </Button>
      </Tooltip>
    </div>
  )
}
