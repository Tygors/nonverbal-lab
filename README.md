# Nonverbal Lab

**Open tools and atlases for facial action units, micro-expressions and movement. The first atlas is 52 AU combinations from CASME II, FACS/EMFACS and the MELAB guide, rendered on three different faces. A second atlas adds head/gaze and arm/hand micro-movements, a third retargets eight Mixamo actions — seven standing gestures plus a seated baseline — onto both avatars, and a fourth puts AU expressions and head/gaze movements on one timeline. Browse, compare, slow down, step through, and reuse the data and pipeline.**

[中文说明](README.zh-CN.md) · **Live:** <https://tygors.github.io/nonverbal-lab/> · **Repo:** <https://github.com/Tygors/nonverbal-lab>

![Atlas hero](screenshots/hero_en.png)

## What's inside

- **156 one-second clips** — 52 combinations × 3 models (`facecap`, `Avaturn`, `AvatarSDK`), 24 fps, 600×734, no baked-in labels.
- **45 micro-movement clips** — 11 head/gaze movements × 3 models and 6 arm/hand movements × 2 avatars, 1 second at 24 fps. Facecap has no body, so its arm cells are shown as a disabled tile.
- **16 Mixamo clips** — thinking, wave, point, talking, arguing, idle and look-around, plus a seated idle on a neutral stool, retargeted onto Avaturn and AvatarSDK at 30 fps; 3-second excerpts from longer native clips, full-body framing, single playback.
- **36 AU × movement clips** — four FACS prototypes × three head/gaze actions (nod, tilt, gaze aversion) on all three models, one second at 24 fps; facial morphs and head/gaze bones are sampled on the same timeline.
- **A bilingual interactive page** — filter by emotion/body part or source, compare three faces in sync, scrub from 0.1–1×, step frame by frame, copy a permalink.
- **A live 3D viewer** — load any of the three GLBs, pick a combination, and drag intensity from 0–1 in real time; Pulse runs a one-second rise and fall.
- **Data** — `data/combos.json` (55 records, 52 renderable, bilingual fields + AU keys), `data/au_map.json`, `data/movements.json` (17 movement definitions with per-model support and motion channels), `data/mixamo.json` (8 action records, groups and native/excerpt lengths) and `data/combo_moves.json` (12 AU × movement records).
- **Models** — the three GLBs and facecap texture in `assets/`, so you can re-render immediately.
- **Scripts** — Blender renderers, ffmpeg compositor, page generator, Mixamo FBX retargeter.

## Quick start

No build step. Open `index.html`, or serve the folder:

```bash
cd nonverbal-lab
python3 scripts/serve.py 8010
# http://localhost:8010/ — Range-enabled, so frame stepping and scrubbing work
```

The page is English by default; switch to 中文 in the top-right corner. The choice is remembered locally. **Live 3D needs to be served over HTTP** (the local server above, or GitHub Pages); browsers block module imports from `file://`.

## What you can do with it

| | |
|---|---|
| **Browse** | Filter happiness, surprise, sadness, fear, anger, disgust, negative/repression; or show only CASME II, FACS or MELAB. |
| **Compare** | The same AU set and intensity on three faces, played in sync. |
| **Slow down** | 0.1–1× playback, ±1 frame, a shared timeline. Micro-expressions last 0.1–0.5 s; this is the point. |
| **Pose** | Head, neck and gaze sliders drive the avatars' Mixamo bones directly; facecap has only a head, with eyes rotating separately. |
| **Micro-movements** | Head/gaze on all three models and arm/hand on the two avatars; filter by body part or source and play the columns in sync. |
| **Mixamo gestures and seated** | Seven standing actions plus a seated idle retargeted onto both avatars; filter by gesture/speech/baseline/seated, play both columns in sync, scrub the 3-second excerpt. |
| **AU × movement** | Four FACS prototypes × three head/gaze actions on three faces, one-second loops; filter by expression or movement, sync and step through. |
| **Reuse** | JSON data, Blender scripts, ffmpeg compositing. Plug in your own model or encoding. |

![Live 3D viewer](screenshots/live_en.png)

![Atlas lab](screenshots/lab_en.png)

![Micro-movement atlas](screenshots/moves_en.png)

![Mixamo gesture library](screenshots/mixamo_en.png)

![AU × movement](screenshots/combo_en.png)

## Repository layout

```
data/combos.json        55 combination records (52 renderable), bilingual
data/au_map.json        AU → ARKit key mapping
data/movements.json     17 movement definitions, support matrix and motion channels
data/mixamo.json        8 action records, groups and native/excerpt lengths
data/combo_moves.json   12 AU × movement records, per-model support and peak frames
media/clips/            156 clean 1-second MP4s (600×734), by model and emotion
media/stills/           peak-frame WebP stills / video posters
media/move/             45 micro-movement clips + stills (head/gaze + arm/hand)
media/mixamo/           16 gesture/seated clips + stills (two avatars, 30 fps, 3 s)
media/combo/            36 AU × movement clips + stills (three models, 24 fps, 1 s)
media/compare/          7 emotion comparison reels + all.mp4
media/keys/             base-key stills for the two avatars
media/sheets/           base-key and still-comparison sheets
scripts/                data, render, compose, site-build scripts
assets/                 facecap / Avaturn / AvatarSDK GLBs + texture (see NOTICE.md)
docs/                   method and references
index.html              generated by scripts/build_site.py
```

## Re-render

Requirements: Blender 5.x, Python 3 with Pillow, ffmpeg.

```bash
# Facecap (52 keys)
blender -b -P scripts/render_facecap.py

# Avatars (72 / 66 keys, keys spread over several meshes)
blender -b -P scripts/render_avatar.py -- assets/avaturn.glb avaturn
blender -b -P scripts/render_avatar.py -- assets/avatarsdk.glb avatarsdk

# Label, encode MP4s, stills, comparison reels
python3 scripts/compose.py

# Micro-movements (head/gaze on all three; arms/hands on the avatars)
blender -b -P scripts/render_move.py -- --glb assets/facecap.glb --tag facecap --slug all
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_move.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_move.py
python3 scripts/build_move_data.py

# Mixamo gestures (needs your own FBX in local/experiments/mixamo/)
blender -b -P scripts/render_mixamo.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_mixamo.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_mixamo.py
python3 scripts/build_mixamo_data.py

# AU × movement (one pair; loop over scripts/combo_pairs_data.py for the set)
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
python3 scripts/compose_combo.py
python3 scripts/build_combo_data.py

# Rebuild the page
python3 scripts/build_data.py
python3 scripts/build_site.py
```

## Add a model or an encoding

- **Model:** drop a GLB with ARKit/Oculus blendshape names into `assets/`, register it in `scripts/render_avatar.py` / `scripts/compose.py`. Both `mouthSmile_L` and `mouthSmileLeft` naming schemes are supported; keys spread over multiple meshes are applied across all of them.
- **Encoding:** add a record to `data/combos.json` (`source`, `combo`, `noteZh`, `noteEn`), then re-render. `rendered:false` keeps combinations that need missing keys (e.g. AU38/40 nostril movements).

Data shape:

```json
{
  "emotion": "sadness",
  "source": "casme2",
  "combo": "AU15",
  "slug": "casme2_AU15",
  "auKeys": { "mouthFrown_L": 1.0, "mouthFrown_R": 1.0 },
  "noteZh": "CASME II V 类 · 该组 20 例",
  "noteEn": "CASME II class V · 20 samples in this class",
  "rendered": true
}
```

## Sources

- **CASME II objective classes** — Wang et al., *Objective Classes for Micro-Facial Expression Recognition* (2017). 7 AU classes; 3 combinations need AU38/40 and are kept as `rendered:false`.
- **FACS / EMFACS** — Ekman & Friesen. Six prototype combinations; sets vary slightly by coding manual.
- **MELAB simplified guide** — the AU → emotion table on the MELAB page, kept as a comparison source, not ground truth.
- **ARKit blendshapes** — 52 movement descriptors, not emotions; Apple's documentation has no emotion labels.
- **MA-52 micro-actions** — Guo et al. (2024), IEEE TCSVT, arXiv:2403.05234. 7 body-level / 52 action-level labels; used as a taxonomy only, no dataset media is redistributed.
- **MUMIN** — Allwood et al. (2007). Head and gaze coding values; the atlas’s head/gaze labels follow this vocabulary.
- **McNeill** — gesture types and phases (beat, deictic, iconic, metaphoric); used as a coding vocabulary for arm/hand movements.
- **iMiGUE / SMG** — related micro-gesture datasets (CVPR 2021; IJCV 2023); cited for context, no media redistributed.
- **Mixamo** — Adobe's animation library. Eight actions (seven standing plus a seated idle) were downloaded and retargeted onto the two avatars; raw FBX files are not redistributed. The retargeting, stool/floor setup and 3-second excerpts are this project's work.
- **AU × movement pairs** — four FACS prototype AU sets paired with three MUMIN-style head/gaze actions (nod, tilt, gaze aversion). The pairing is a visualisation choice, not a published coding standard.

## Limitations

- All three faces are synthetic/virtual characters; none corresponds to a real person.
- Intensity is fixed at **0.7** and slowed to 1 s. Real micro-expressions are roughly 0.1–0.3 intensity and 0.1–0.5 seconds.
- This is an encoding visualisation, **not a lie detector or diagnostic tool**. Bond & DePaulo (2006) put lie-detection accuracy at 54%.
- CASME II raw videos are not included and cannot be redistributed; the atlas only reproduces the published AU combinations.
- Micro-movement media is rendered from the same three GLBs; MA-52, iMiGUE and SMG are cited as taxonomies only — no dataset video is redistributed.
- Facecap has no body or hands, so it only appears in head/gaze rows. Arm and hand rows show a disabled tile for it.
- Self-touch (touching the nose, covering the face, crossing arms), seated actions and prop actions need IK or scene setup and are not included yet.
- The Mixamo clips are 3-second excerpts from 4–21-second native clips, not seamless loops; the page plays them once with a replay control. Hips translation is ignored, so root motion is not preserved.
- The seated clip is a static seated idle. The floor is aligned to the shoe soles and the stool seat is placed below the hips; a stand-to-sit transition would need the Hips translation and is not included yet.
- Retargeting copies world-space bone orientations; it does not simulate cloth or contact. Raw Mixamo FBX files are not included in the repository.
- The AU × movement set currently covers head/gaze actions; arm and body combinations are next. facecap has no body but does support these head/gaze pairs, so all three models appear in that section.
- Model/media licensing is documented in [NOTICE.md](NOTICE.md). Verify before commercial use.

## Roadmap

- Extend AU × movement to arm and body actions on the avatars.
- Self-touch, crossed arms and seated transitions: build on the IK prototype (hand target, elbow pole, face/chest colliders) and copy Hips translation for stand-to-sit.
- More encodings and models, plus AU mapping/visualisation tools.
- Keep the same data-first shape: JSON records in, rendered clips and a browsable page out.

## License

- **Code:** MIT — see [LICENSE](LICENSE).
- **Data:** CC BY 4.0 — see [DATA-LICENSE.md](DATA-LICENSE.md).
- **Demo media:** rendered by this project and distributed with the repo; third-party model and Mixamo animation provenance and caveats in [NOTICE.md](NOTICE.md).
