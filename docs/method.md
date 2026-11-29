# Method

## Combinations

| Source | Rendered | Total | Notes |
|---|---:|---:|---|
| CASME II objective classes | 33 | 36 | AU38/40 nostril movements have no ARKit keys; 3 combinations are kept as `rendered:false` |
| FACS/EMFACS prototypes | 6 | 6 | Prototype sets vary slightly by coding manual |
| MELAB simplified guide | 13 | 13 | Comparison source; not treated as ground truth |

The 55 records live in `data/combos.json`. The AU → ARKit key mapping is in `data/au_map.json`.

## Models

| Model | Face keys | Structure |
|---|---:|---|
| facecap | 52 | One head mesh + separate eyes/teeth; ARKit-style names (`mouthSmile_L`) |
| Avaturn | 72 | Head, eyes, eyelashes, teeth, tongue; camelCase names (`mouthSmileLeft`); Mixamo body rig |
| AvatarSDK | 66 | Same structure; camelCase names |

Key names are normalised: `_L` → `Left`, `_R` → `Right`. Keys are applied to every mesh that has them.

## Timing

1 second at 24 fps:

| Frames | State |
|---|---|
| 1–4 | neutral |
| 5–10 | ramp up (smoothstep) |
| 11–18 | hold at peak |
| 19–23 | ramp down |
| 24 | neutral |

Only 13 unique frames are rendered; the peak hold and neutral frames are duplicated during compositing. This keeps the render load down without changing the video.

## Intensity

All combinations use **0.7** of the model's peak blendshape value. This is a readability choice: real micro-expressions are often 0.1–0.3 and last 0.1–0.5 seconds. At true micro intensity, most eye-region AUs are nearly invisible in a full-face shot; close-ups, slow motion and difference layers are required. The site exposes playback speed and single-frame stepping for that reason.

## Camera and lighting

- Front view, 600×733 (clips) or 720×880 (stills).
- Camera distance is derived from the head bounding box (roughly 1.9–2.0 × head height), 85 mm lens.
- Three area lights: warm key, cool fill, white rim. Dark background.
- No colour management beyond AgX / Medium High Contrast in Blender.

## Live 3D rig

The page writes blendshape weights directly, but head, neck and gaze are driven by bones rather than morph targets:

| Model | Head | Neck | Eyes |
|---|---|---|---|
| Avaturn | `Head` | `Neck` | `LeftEye` / `RightEye` |
| AvatarSDK | `Head` | `Neck1` | `LeftEye` / `RightEye` |
| facecap | `grp_transform` (head, eyes and teeth together) | — | `grp_eyeLeft` / `grp_eyeRight` |

World-space rotation axes are mapped into each bone's parent space at rest, then composed with the stored rest quaternion. A head slider splits its angle between neck and head (40/60) for a natural turn; a reset returns every driven bone to its exact rest pose.

## Reducing to a compact key set

Each combination is a flat dictionary of blendshape weights. When two AUs write the same key (for example AU25 and AU26 both use `jawOpen`), the maximum weight wins. This is why `AU25+26` behaves like a jaw opening rather than a separate “lips part” state.

## Unsupported combinations

- `AU4+38`, `AU4+40`, `AU4+5+40`: AU38 (nostril dilator) and AU40 (nostril compressor) have no ARKit blendshape. The records stay in the data with `rendered:false` so the gap is explicit.

## Reproduction

```bash
blender -b -P scripts/render_facecap.py
blender -b -P scripts/render_avatar.py -- assets/avaturn.glb avaturn
blender -b -P scripts/render_avatar.py -- assets/avatarsdk.glb avatarsdk
python3 scripts/compose.py
python3 scripts/build_data.py
python3 scripts/build_site.py
```

Raw frames are written under `media/_raw/` and ignored by git. Labels, MP4s, WebP stills and comparison reels are written into `media/`.
