import { forwardRef, type ButtonHTMLAttributes } from 'react'
import { cva, type VariantProps } from 'class-variance-authority'
import { cn } from '@/lib/utils'

const button = cva(
  'inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-xl font-medium transition-colors duration-150 disabled:pointer-events-none disabled:opacity-40 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent/70 focus-visible:ring-offset-2 focus-visible:ring-offset-bg',
  {
    variants: {
      variant: {
        primary: 'bg-accent text-[#07080b] hover:bg-accent-2 shadow-[0_8px_24px_rgba(124,155,255,.18)]',
        secondary: 'bg-panel-3 text-fg border border-line-2 hover:border-line-3 hover:bg-[#1b2029]',
        ghost: 'text-dim hover:text-fg hover:bg-white/[.05]',
        outline: 'border border-line-2 text-fg hover:border-line-3 hover:bg-white/[.04]',
        subtle: 'bg-white/[.045] text-fg hover:bg-white/[.075]',
      },
      size: {
        sm: 'h-8 px-2.5 text-[11px]',
        md: 'h-9 px-3.5 text-[12px]',
        lg: 'h-11 px-5 text-[13px]',
        icon: 'h-9 w-9',
        iconSm: 'h-8 w-8',
      },
    },
    defaultVariants: { variant: 'secondary', size: 'md' },
  },
)

export type ButtonProps = ButtonHTMLAttributes<HTMLButtonElement> & VariantProps<typeof button>

export const Button = forwardRef<HTMLButtonElement, ButtonProps>(function Button(
  { className, variant, size, type = 'button', ...props },
  ref,
) {
  return <button ref={ref} type={type} className={cn(button({ variant, size }), className)} {...props} />
})
