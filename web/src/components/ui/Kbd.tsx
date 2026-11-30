import type { ReactNode } from 'react'
import { cn } from '@/lib/utils'

export function Kbd({ children, className }: { children: ReactNode; className?: string }) {
  return (
    <kbd
      className={cn(
        'mono inline-flex h-6 min-w-6 items-center justify-center rounded-md border border-line-2 bg-black/30 px-1.5 text-[10px] text-dim',
        className,
      )}
    >
      {children}
    </kbd>
  )
}
