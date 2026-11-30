import { assetUrl } from '@/lib/url'

const clip = (path: string) => assetUrl(path)

export const media = {
  atlasClip: (model: string, emotion: string, slug: string) =>
    clip(`media/clips/${model}/${emotion}/${slug}.mp4`),
  atlasStill: (model: string, emotion: string, slug: string) =>
    clip(`media/stills/${model}/${emotion}/${slug}.webp`),
  compare: (emotion: string) => clip(`media/compare/${emotion}.mp4`),
  moveClip: (model: string, group: string, slug: string) =>
    clip(`media/move/clips/${model}/${group}/${slug}.mp4`),
  moveStill: (model: string, group: string, slug: string) =>
    clip(`media/move/stills/${model}/${group}/${slug}.webp`),
  mixamoClip: (model: string, slug: string) => clip(`media/mixamo/clips/${model}/${slug}.mp4`),
  mixamoStill: (model: string, slug: string) => clip(`media/mixamo/stills/${model}/${slug}.webp`),
  comboClip: (model: string, moveSlug: string, auSlug: string) =>
    clip(`media/combo/clips/${model}/${moveSlug}/${auSlug}.mp4`),
  comboStill: (model: string, moveSlug: string, auSlug: string) =>
    clip(`media/combo/stills/${model}/${moveSlug}/${auSlug}.webp`),
  hero: () => clip('media/hero/avaturn_smile.mp4'),
  glb: (model: string) =>
    clip(
      model === 'facecap'
        ? 'assets/facecap_viewer.glb'
        : model === 'avaturn'
          ? 'assets/avaturn.glb'
          : 'assets/avatarsdk.glb',
    ),
}

export type ClipKind = 'loop' | 'once'

export type ClipDescriptor = {
  fps: number
  frames: number
  loop: boolean
  speedMin: number
  speedMax: number
}

export const clip24: ClipDescriptor = {
  fps: 24,
  frames: 24,
  loop: true,
  speedMin: 0.1,
  speedMax: 1,
}

export const clip30: ClipDescriptor = {
  fps: 30,
  frames: 90,
  loop: false,
  speedMin: 0.25,
  speedMax: 1,
}
