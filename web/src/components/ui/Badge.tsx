import type { HTMLAttributes } from 'react'
import { cn } from '@/lib/utils'

export function Badge({
  className,
  tone = 'neutral',
  ...props
}: HTMLAttributes<HTMLSpanElement> & { tone?: 'neutral' | 'accent' | 'amber' | 'mint' | 'rose' }) {
  const tones = {
    neutral: 'border-line-2 bg-white/[.035] text-dim',
    accent: 'border-accent/30 bg-accent/10 text-accent-2',
    amber: 'border-amber/30 bg-amber/10 text-amber',
    mint: 'border-mint/30 bg-mint/10 text-mint',
    rose: 'border-rose/30 bg-rose/10 text-rose',
  } as const
  return (
    <span
      className={cn(
        'inline-flex items-center gap-1 rounded-full border px-2 py-0.5 text-[10px] font-medium tracking-wide',
        tones[tone],
        className,
      )}
      {...props}
    />
  )
}
