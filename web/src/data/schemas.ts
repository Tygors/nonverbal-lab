import { z } from 'zod'

export const ModelSchema = z.object({
  key: z.string(),
  name: z.string().optional(),
  capZh: z.string().optional(),
  capEn: z.string().optional(),
  zh: z.string().optional(),
  en: z.string().optional(),
  body: z.boolean().optional(),
})
export type ModelInfo = z.infer<typeof ModelSchema>

export const EmotionSchema = z.object({
  key: z.string(),
  zh: z.string(),
  en: z.string(),
  n: z.number().optional(),
})
export type EmotionInfo = z.infer<typeof EmotionSchema>

export const GroupSchema = z.object({
  key: z.string(),
  zh: z.string(),
  en: z.string(),
})
export type GroupInfo = z.infer<typeof GroupSchema>

export const ComboSchema = z.object({
  emotion: z.string(),
  emotionZh: z.string(),
  emotionEn: z.string(),
  source: z.string(),
  sourceZh: z.string(),
  sourceEn: z.string(),
  combo: z.string(),
  slug: z.string(),
  noteZh: z.string(),
  noteEn: z.string(),
  rendered: z.boolean(),
  auKeys: z.record(z.string(), z.number()).nullable(),
})
export type Combo = z.infer<typeof ComboSchema>

export const CombosFileSchema = z.object({
  title: z.string(),
  titleZh: z.string(),
  intensity: z.number(),
  fps: z.number(),
  duration: z.number(),
  models: z.array(ModelSchema),
  emotions: z.array(EmotionSchema),
  combos: z.array(ComboSchema),
})

const ChannelSchema = z.union([z.number(), z.array(z.tuple([z.number(), z.number()]))])

export const MovementSchema = z.object({
  slug: z.string(),
  group: z.string(),
  source: z.string(),
  labelZh: z.string(),
  labelEn: z.string(),
  definitionZh: z.string(),
  definitionEn: z.string(),
  framing: z.string(),
  support: z.record(z.string(), z.boolean()),
  spec: z.object({
    base: z.record(z.string(), z.unknown()).optional(),
    channels: z.record(z.string(), ChannelSchema),
    profile: z.unknown().optional(),
  }),
  duration: z.number(),
  fps: z.number(),
  peakFrame: z.number(),
  rendered: z.record(z.string(), z.boolean()),
  show: z.boolean(),
})
export type Movement = z.infer<typeof MovementSchema>

export const MovementsFileSchema = z.object({
  groups: z.array(GroupSchema),
  sources: z.array(GroupSchema),
  models: z.array(ModelSchema),
  items: z.array(MovementSchema),
})

export const MixamoItemSchema = z.object({
  slug: z.string(),
  group: z.string(),
  source: z.string(),
  file: z.string(),
  labelZh: z.string(),
  labelEn: z.string(),
  definitionZh: z.string(),
  definitionEn: z.string(),
  nativeFrames: z.number(),
  stillFrame: z.number(),
  fps: z.number(),
  frames: z.number(),
  duration: z.number(),
  nativeDuration: z.number(),
  rendered: z.record(z.string(), z.boolean()),
  show: z.boolean(),
  seated: z.boolean().optional(),
})
export type MixamoItem = z.infer<typeof MixamoItemSchema>

export const MixamoFileSchema = z.object({
  fps: z.number(),
  frames: z.number(),
  groups: z.array(GroupSchema),
  sources: z.array(GroupSchema),
  models: z.array(ModelSchema),
  items: z.array(MixamoItemSchema),
})

export const ComboMoveItemSchema = z.object({
  slug: z.string(),
  auSlug: z.string(),
  moveSlug: z.string(),
  auCombo: z.string(),
  source: z.string(),
  sourceZh: z.string(),
  sourceEn: z.string(),
  emotion: z.string(),
  emotionZh: z.string(),
  emotionEn: z.string(),
  group: z.string(),
  labelZh: z.string(),
  labelEn: z.string(),
  definitionZh: z.string(),
  definitionEn: z.string(),
  support: z.record(z.string(), z.boolean()),
  framing: z.string(),
  duration: z.number(),
  fps: z.number(),
  frames: z.number(),
  peakFrame: z.number(),
  rendered: z.record(z.string(), z.boolean()),
  show: z.boolean(),
})
export type ComboMove = z.infer<typeof ComboMoveItemSchema>

export const ComboMovesFileSchema = z.object({
  fps: z.number(),
  frames: z.number(),
  emotions: z.array(EmotionSchema),
  movements: z.array(GroupSchema.extend({ group: z.string() })),
  models: z.array(ModelSchema),
  items: z.array(ComboMoveItemSchema),
})

export type CombosFile = z.infer<typeof CombosFileSchema>
export type MovementsFile = z.infer<typeof MovementsFileSchema>
export type MixamoFile = z.infer<typeof MixamoFileSchema>
export type ComboMovesFile = z.infer<typeof ComboMovesFileSchema>

export type Catalog = {
  combos: CombosFile
  movements: MovementsFile
  mixamo: MixamoFile
  combosMoves: ComboMovesFile
}
