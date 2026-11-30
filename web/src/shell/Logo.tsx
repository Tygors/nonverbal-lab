export function Logo({ size = 26 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 32 32" fill="none" aria-hidden="true">
      <rect x="0.5" y="0.5" width="31" height="31" rx="9" fill="#0b0d12" stroke="rgba(255,255,255,.09)" />
      <circle cx="16" cy="16" r="7.2" stroke="#7c9bff" strokeWidth="1.6" />
      <path d="M9.6 16h12.8" stroke="rgba(124,155,255,.35)" strokeWidth="1" />
      <circle cx="16" cy="16" r="2.2" fill="#e8b96d" />
      <circle cx="16" cy="16" r="10.6" stroke="rgba(124,155,255,.13)" strokeWidth="1" strokeDasharray="1.5 3" />
    </svg>
  )
}
