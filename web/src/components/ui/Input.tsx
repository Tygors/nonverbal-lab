import { forwardRef, type InputHTMLAttributes } from 'react'
import { cn } from '@/lib/utils'

export const Input = forwardRef<HTMLInputElement, InputHTMLAttributes<HTMLInputElement>>(
  function Input({ className, ...props }, ref) {
    return (
      <input
        ref={ref}
        className={cn(
          'h-9 w-full rounded-xl border border-line-2 bg-black/25 px-3 text-[12px] text-fg placeholder:text-dim-2 outline-none transition-colors focus:border-accent/50',
          className,
        )}
        {...props}
      />
    )
  },
)
