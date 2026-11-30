import { Loader2 } from 'lucide-react'
import { cn } from '@/lib/utils'

export function Skeleton({ className }: { className?: string }) {
  return <div className={cn('skeleton', className)} />
}

export function Spinner({ className }: { className?: string }) {
  return <Loader2 size={16} className={cn('animate-spin text-accent', className)} />
}

export function LoadingBlock({ label }: { label: string }) {
  return (
    <div className="flex min-h-[240px] flex-col items-center justify-center gap-3 text-dim">
      <Spinner className="h-5 w-5" />
      <p className="text-[12px]">{label}</p>
    </div>
  )
}
