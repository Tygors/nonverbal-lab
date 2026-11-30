import { clsx, type ClassValue } from 'clsx'
import { twMerge } from 'tailwind-merge'

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

export function clamp(value: number, min: number, max: number) {
  return Math.max(min, Math.min(max, value))
}

export function pad2(value: number) {
  return String(value).padStart(2, '0')
}

export function formatSeconds(value: number, digits = 2) {
  return value.toFixed(digits)
}

export function formatSource(key: string) {
  if (key === 'casme2') return 'CASME II'
  if (key === 'melab') return 'MELAB'
  if (key === 'facs') return 'FACS'
  if (key === 'ma52') return 'MA-52'
  if (key === 'mumin') return 'MUMIN'
  if (key === 'mcneill') return 'McNeill'
  if (key === 'mixamo') return 'Mixamo'
  return key
}

export function formatModel(key: string) {
  if (key === 'facecap') return 'facecap'
  if (key === 'avaturn') return 'Avaturn'
  if (key === 'avatarsdk') return 'AvatarSDK'
  return key
}

export function formatEmotion(key: string) {
  const map: Record<string, string> = {
    happiness: 'Happiness',
    surprise: 'Surprise',
    sadness: 'Sadness',
    fear: 'Fear',
    anger: 'Anger',
    disgust: 'Disgust',
    negative: 'Negative',
  }
  return map[key] ?? key
}
