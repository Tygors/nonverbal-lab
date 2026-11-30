# Nonverbal Lab

**An open atlas of facial action units: 52 FACS/AU combinations rendered as one-second loops on three synthetic heads — plus micro-movements, Mixamo actions, AU × movement combinations and a live 3D stage.**

[中文说明](README.zh-CN.md) · **[Live demo →](https://tygors.github.io/nonverbal-lab/)** · [Method](docs/method.md) · [Data](data/)

![A CG head and two avatars morphing through a smile AU combination in sync](screenshots/hero_compare.gif)

A CG head (facecap), a female avatar (Avaturn) and a male avatar (AvatarSDK) morphing through the same AU combination on one timeline. Every clip is a free 1-second, 24 fps loop; the [live workbench](https://tygors.github.io/nonverbal-lab/) adds filtering, slow-mo, frame stepping, side-by-side comparison and real-time 3D.

![Nonverbal Lab workbench](screenshots/hero_en.png)

## What's inside

- **156 AU clips** — 52 combinations × 3 models (`facecap`, `Avaturn`, `AvatarSDK`), 24 fps, 600×734, no baked-in labels.
- **45 micro-movement clips** — 11 head/gaze movements × 3 models and 6 arm/hand movements × 2 avatars, 1 second at 24 fps. facecap has no body, so arm/hand cells are disabled.
- **16 Mixamo clips** — thinking, wave, point, talking, arguing, idle and look-around, plus a seated idle on a neutral stool, retargeted onto Avaturn and AvatarSDK at 30 fps; 3-second excerpts.
- **36 AU × movement clips** — four FACS prototypes × three head/gaze actions (nod, tilt, gaze aversion) on all three models, one second at 24 fps; facial morphs and head/gaze bones are sampled on the same timeline.
- **A workbench UI** — six workspaces (Atlas, Micro-movements, Mixamo, AU × Moves, Live 3D, About), a filterable sidebar, one synchronized stage, a unified transport, focus/compare dialogs, a command palette, keyboard shortcuts, bilingual copy and shareable URLs.
- **Live 3D** — load any of the three GLBs, pick a combination and drag intensity from 0–1; the head, neck and gaze sliders rotate the rig. Pulse runs a one-second rise and fall.
- **Data** — `data/combos.json` (55 records, 52 renderable), `data/au_map.json`, `data/movements.json` (17 definitions), `data/mixamo.json` (8 actions) and `data/combo_moves.json` (12 pairs).
- **Models** — the three GLBs and facecap texture in `assets/`, so you can re-render immediately.

## Workbench

The web app lives in [`web/`](web/) and is built with React 19, TypeScript, Vite, Tailwind CSS, Radix primitives and Motion. The page fetches the four JSON catalogs at runtime and serves the rendered media from the repository.

- **One workspace at a time** — the top switcher and mobile bottom tabs replace the old single long page.
- **One player** — 24 fps/24-frame loops, 30 fps/90-frame single-play Mixamo excerpts and stills share the same transport and sync logic.
- **URL state** — `?view=atlas&item=casme2_AU6%2B12&emotion=happiness&mode=video` (and equivalents for the other views, including `view=live` with `model`, `item`, `intensity`, `headYaw`, `gazeYaw`, etc.). Old `?only=*` and `#...` links are migrated automatically.
- **Keyboard** — Space play/pause, ←/→ step, R restart, L loop, `/` or ⌘K search, 1–6 switch workspace, `?` shortcuts.
- **No re-render required** — the workbench reads the existing `data/` and `media/` trees.

### Quick start

Requires Node 24 or newer for the workbench. Python 3, Blender 5.x and ffmpeg are only needed to re-render media.

```bash
cd web
npm install
npm run dev
# http://localhost:5173/
```

Production build and local preview of the assembled site:

```bash
cd web
npm run build:site          # Vite build + assemble data/media/assets into ../dist
cd ..
python3 scripts/serve.py 8010 --root dist
# http://localhost:8010/ — Range-enabled, so frame stepping and scrubbing work
```

These services are **on demand only** — stop them with `Ctrl-C`; nothing needs to stay running. See [docs/local-dev.md](docs/local-dev.md) for the start/stop commands.

Deployment: push to `main`. [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) builds the app, assembles the tracked `data/`, `media/` and `assets/`, and deploys the `dist/` artifact to GitHub Pages. The Pages source must be **GitHub Actions** (one-time repository setting). The app uses relative asset paths, so it works under `/nonverbal-lab/` and on a local server.

![Micro-movements workspace](screenshots/moves_en.png)

![Mixamo workspace](screenshots/mixamo_en.png)

![AU × movement workspace](screenshots/combo_en.png)

![Live 3D](screenshots/live_en.png)

## Repository layout

```
web/                       React/Vite workbench (source)
.github/workflows/         Pages deploy + pull-request CI
data/combos.json           55 AU combination records (52 renderable), bilingual
data/au_map.json           AU → ARKit key mapping
data/movements.json        17 movement definitions, support matrix and motion channels
data/mixamo.json           8 Mixamo action records, groups and native/excerpt lengths
data/combo_moves.json      12 AU × movement records
media/clips/               156 clean 1-second MP4s (600×734), by model and emotion
media/stills/              peak-frame WebP stills / video posters
media/move/                45 micro-movement clips + stills
media/mixamo/              16 gesture/seated clips + stills (two avatars, 30 fps, 3 s)
media/combo/               36 AU × movement clips + stills (three models, 24 fps, 1 s)
media/compare/             7 emotion comparison reels + all.mp4 (used by the Atlas compare dialog)
media/keys/ · media/sheets/ base-key stills and contact sheets
assets/                    three GLBs + texture; third-party provenance in NOTICE.md
docs/                      method and references
scripts/                   data, Blender, ffmpeg and Pages assembly scripts
```

## Re-render the media

Requirements: Blender 5.x, Python 3 with Pillow, ffmpeg. The workbench does not need to be rebuilt to pick up new data/media, but the Pages artifact does need a new deploy.

```bash
# Facecap (52 keys)
blender -b -P scripts/render_facecap.py

# Avatars (72 / 66 keys)
blender -b -P scripts/render_avatar.py -- assets/avaturn.glb avaturn
blender -b -P scripts/render_avatar.py -- assets/avatarsdk.glb avatarsdk
python3 scripts/compose.py

# Micro-movements
blender -b -P scripts/render_move.py -- --glb assets/facecap.glb --tag facecap --slug all
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_move.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_move.py
python3 scripts/build_move_data.py

# Mixamo actions (needs your own FBX in local/experiments/mixamo/)
blender -b -P scripts/render_mixamo.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_mixamo.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_mixamo.py
python3 scripts/build_mixamo_data.py

# AU × movement (one pair; loop over scripts/combo_pairs_data.py for the set)
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
python3 scripts/compose_combo.py
python3 scripts/build_combo_data.py
```

Raw frames are written under `media/_raw*` and ignored by git. The original Mixamo FBX files live only in the gitignored `local/experiments/mixamo/` workspace and are not redistributed.

## Sources

- **CASME II objective classes** — Wang et al., *Objective Classes for Micro-Facial Expression Recognition* (2017). Seven AU classes; 36 combinations, 33 renderable.
- **FACS / EMFACS** — Ekman & Friesen. Six prototype combinations; sets vary slightly by coding manual.
- **MELAB simplified guide** — the AU → emotion table on the MELAB page, kept as a comparison source, not ground truth.
- **ARKit blendshapes** — 52 movement descriptors, not emotions.
- **MA-52** — Guo et al. (2024), IEEE TCSVT, arXiv:2403.05234. Used as a taxonomy only; no dataset media is redistributed.
- **MUMIN** — Allwood et al. (2007). Head and gaze coding values.
- **McNeill** — gesture types and phases; used as a neutral arm/hand vocabulary.
- **Mixamo** — Adobe's animation library. Eight actions were downloaded and retargeted; raw FBX files are not redistributed.
- **AU × movement pairs** — four FACS prototypes paired with three MUMIN-style head/gaze actions; the pairing is a visualisation choice, not a published joint coding standard.

## Limitations

- All three faces are synthetic/virtual characters; none corresponds to a real person.
- Pre-rendered clips use intensity **0.7** and one-second timing for readability. Real micro-expressions are roughly 0.1–0.3 intensity and 0.1–0.5 seconds.
- This is an encoding visualisation, **not a lie detector or diagnostic tool**. Bond & DePaulo (2006) put lie-detection accuracy at 54%.
- CASME II raw videos, MA-52, iMiGUE and SMG media are not included and cannot be redistributed.
- facecap has no body or hands, so it appears only in head/gaze and head/gaze combination rows.
- Self-touch, crossed arms, seated transitions and prop actions need IK or scene setup and are not included yet. The seated clip is a static seated idle.
- The mixamo clips are 3-second excerpts from 4–21-second native clips, not seamless loops; the page plays them once with a replay control. Hips translation is ignored, so root motion is not preserved.
- Model and media licensing is documented in [NOTICE.md](NOTICE.md). Verify before commercial use.

## Roadmap

- Extend AU × movement to arm and body actions on the avatars.
- Self-touch, crossed arms and seated transitions: build on the IK prototype and copy Hips translation.
- More encodings and models, plus AU mapping/visualisation tools.
- Keep the data-first shape: JSON in, rendered clips out, a workbench that reads both.

## If it's useful

If this saves you time in teaching, research or an avatar pipeline, a star helps other people find it. Corrections and pointers to better sources are welcome.

## License

- **Code:** MIT — see [LICENSE](LICENSE).
- **Data:** CC BY 4.0 — see [DATA-LICENSE.md](DATA-LICENSE.md).
- **Demo media:** rendered by this project and distributed with the repo; third-party model and Mixamo animation provenance and caveats are in [NOTICE.md](NOTICE.md).
- **Web dependencies:** React, Vite, Tailwind CSS, Radix, Motion, TanStack Query, three.js and the other packages are installed from npm under their respective licenses; the built Pages artifact includes the required notices where applicable.
