import type { ButtonHTMLAttributes } from 'react'
import { cn } from '@/lib/utils'

type ChipProps = ButtonHTMLAttributes<HTMLButtonElement> & {
  active?: boolean
  count?: number
}

export function Chip({ className, active, count, children, ...props }: ChipProps) {
  return (
    <button
      type="button"
      aria-pressed={active}
      className={cn(
        'inline-flex h-8 items-center gap-1.5 rounded-full border px-3 text-[11px] font-medium transition-colors',
        active
          ? 'border-accent/50 bg-accent/15 text-accent-2'
          : 'border-line-2 bg-white/[.025] text-dim hover:border-line-3 hover:text-fg',
        className,
      )}
      {...props}
    >
      <span>{children}</span>
      {count != null && (
        <span className={cn('mono text-[10px]', active ? 'text-accent' : 'text-dim-2')}>{count}</span>
      )}
    </button>
  )
}
