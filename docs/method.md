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

- Front view, 600×734 (clips); stills are 480 px wide WebP.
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

## Micro-movement atlas

The movement atlas uses the same 1-second / 24 fps timing and 600×734 output, but drives bones instead of blendshapes. Motion is stored in `data/movements.json` as semantic channels sampled over normalized time:

| Channel | Meaning | Units |
|---|---|---|
| `headPitch / headYaw / headRoll` | head orientation | degrees |
| `neckShare` | fraction of head rotation given to the neck | 0–1 |
| `gazeYaw / gazePitch` | eye direction | degrees |
| `blink` | eyelid closure | 0–1 |
| `armRaise / armAbduct` | shoulder forward raise / sideways lift | degrees |
| `armTwist` | humerus twist around its own axis (orients the elbow plane) | degrees |
| `elbowBend` | elbow flexion on the forearm's local hinge axis | degrees |
| `wristRoll` | hand twist around the forearm axis | degrees |
| `fingerCurl / thumbCurl / indexCurl` | finger closure on the finger's local hinge | 0–1 |

The renderer (`scripts/render_move.py`) uses two kinds of rotation. Head, neck and the upper arm are rotated around Blender **world** axes and mapped into the bone's current parent space. The elbow, wrist and fingers must use the bone's **local** hinge axes (`ForeArm` local Z, `Hand` local Y, finger local X); using a world axis there makes the elbow hyperextend and the hand look broken. Bones are applied parent-first, so a head turn on `Neck`/`Head`, an arm on `Arm`/`ForeArm`/`Hand`, and finger chains compose naturally. The script resets every driven bone each frame, so clips do not accumulate drift.

Model support:

- **facecap** — `grp_transform` for the whole head and `grp_eyeLeft/Right` for gaze. It has no neck or body; the site shows a disabled “no body” tile in arm/hand rows.
- **Avaturn** — `Head` + `Neck`, `Left/RightArm/ForeArm/Hand`, 3-segment fingers.
- **AvatarSDK** — `Head` + `Neck1`, 4-segment fingers.

The two avatars’ eye bones pivot above and behind the eyeball, so gaze is driven by `eyeLookUp/Down/In/Out` morphs instead. Arm clips start from a base `armLower` pose (~62°) because the GLB rest pose is a T-pose. Arm/hand clips use a three-quarter side camera so forward reaches and finger shapes stay readable.

## AU × movement combinations

Four FACS prototype AU sets (happiness `AU6+12`, surprise `AU1+2+5+26`, sadness `AU1+4+15`, anger `AU4+5+7+23`) are paired with three head/gaze actions (nod, tilt, gaze aversion) on all three models. Each pair is a 24-frame / 1 s clip.

- **Facial layer** — AU weights come from `data/combos.json` and are applied at 0.7 with the same 1 s envelope as the AU atlas: neutral for frames 1–4, a smoothstep rise over 5–10, hold over 11–18, and a fall over 19–23.
- **Motion layer** — head/gaze channels come from `scripts/movements_data.py`. The movement renderer supplies the bone rotations, blink and gaze morphs, and the close-up camera.
- **Combining** — `scripts/render_move.py --combo <au_slug>` resets the pose and morphs each frame, applies the movement, then writes the AU weights on top. facecap has no body but does support the head/gaze actions, so all three models appear.
- **Output** — `media/combo/clips/<model>/<move>/<au>.mp4` plus stills; the data is `data/combo_moves.json`. The pairing is a visualisation choice, not a published coding standard.

## Mixamo gesture retarget

Eight FBX actions are retargeted onto both avatars: seven standing clips (thinking, wave, pointing, talking, arguing, idle, idle look-around) and one seated idle. The FBX files themselves are third-party assets and are not redistributed; the renderer expects them in the gitignored `local/experiments/mixamo/` folder.

- **Timing** — 30 fps. The first 90 frames (3.0 s) of each native clip are rendered. Native lengths range from 4.0 s (seated idle) to 20.8 s (arguing); the page labels each excerpt with its native length.
- **Framing** — full-body three-quarter camera, 600×734, same three-light setup as the facial clips.
- **Retarget** — each frame resets the avatar to rest, then copies each animation bone’s world orientation:

  ```
  q_target = q_current · q_rest_anim⁻¹ · q_rest_avatar
  ```

  Bones are applied parent-first. `mixamorig:` prefixes are normalised and missing bones are skipped, so the same pass drives the two Mixamo rigs. Hips translation is ignored: the preview stays in place and root motion is not preserved.
- **Stills** — a hand-picked frame per action (for example, frame 60 for the point or the seated idle) is exported as the poster.
- **Seated setup** — `Sit_Idle` is rendered with rotations only and a static set. After posing frame 1, the renderer measures the lowest avatar vertex (the shoe sole) and puts the floor there, then places a neutral backless stool with its seat 0.11 m below the `Hips` bone. The seated camera targets the torso; a floor plane and stool are generated procedurally, so they are not separate assets. The sit itself is a static idle — a stand-to-sit transition would need the FBX Hips translation, which the retarget still ignores.
- **Limitations** — no IK, collision or cloth simulation, so hands can pass close to the body without contact. The 3-second cut is not a loop, which is why the page defaults to single playback.

## Reducing to a compact key set

Each combination is a flat dictionary of blendshape weights. When two AUs write the same key (for example AU25 and AU26 both use `jawOpen`), the maximum weight wins. This is why `AU25+26` behaves like a jaw opening rather than a separate “lips part” state.

## Unsupported combinations

- `AU4+38`, `AU4+40`, `AU4+5+40`: AU38 (nostril dilator) and AU40 (nostril compressor) have no ARKit blendshape. The records stay in the data with `rendered:false` so the gap is explicit.

## Workbench

The public page is a React 19 + Vite app in `web/`, not a generated HTML file. It fetches the four JSON catalogs at runtime, renders one workspace at a time (Atlas, Micro-movements, Mixamo, AU × Moves, Live 3D, About), and serves the existing `media/` tree with relative URLs. The player (`web/src/player/PlayerProvider.tsx`) handles 24 fps / 24-frame loops, 30 fps / 90-frame single-play Mixamo excerpts and stills; the URL state supports `?view=...&item=...&emotion=...` and migrates the old `?only=*` / hash links in `web/src/data/legacy.ts`.

For local development:

```bash
cd web
npm install
npm run dev
# http://localhost:5173/
```

`npm run build:site` builds the app and assembles a Pages artifact in `../dist` using only tracked `data/`, `media/`, `assets/`, `docs/` and license files. `scripts/serve.py 8010 --root dist` previews that artifact with HTTP Range support. GitHub Actions deploys the artifact; the Pages source is **GitHub Actions**. Local services are on demand only — stop them with `Ctrl-C`; see `docs/local-dev.md`.

## Reproduction

```bash
blender -b -P scripts/render_facecap.py
blender -b -P scripts/render_avatar.py -- assets/avaturn.glb avaturn
blender -b -P scripts/render_avatar.py -- assets/avatarsdk.glb avatarsdk
python3 scripts/compose.py
python3 scripts/build_data.py

# micro-movements
blender -b -P scripts/render_move.py -- --glb assets/facecap.glb --tag facecap --slug all
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_move.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_move.py
python3 scripts/build_move_data.py

# mixamo gestures (needs your own FBX in local/experiments/mixamo/)
blender -b -P scripts/render_mixamo.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_mixamo.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_mixamo.py
python3 scripts/build_mixamo_data.py

# AU x movement (one pair; loop over scripts/combo_pairs_data.py for the set)
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
python3 scripts/compose_combo.py
python3 scripts/build_combo_data.py

# rebuild the web app and Pages artifact
cd web && npm run build:site
```

Raw frames are written under `media/_raw/`, `media/_raw_move/`, `media/_raw_mixamo/` and `media/_raw_combo/`, all ignored by git. MP4s, WebP stills and comparison reels are written into `media/`.
