# Third-party notice

This repository contains rendered media and 3D model files that come from third-party sources. The MIT license in `LICENSE` covers the code in `scripts/` and the generated page; it does **not** relicense the model assets.

## facecap.glb

- Source: `examples/models/gltf/facecap.glb` in [mrdoob/three.js](https://github.com/mrdoob/three.js), added in [PR #22514](https://github.com/mrdoob/three.js/pull/22514).
- Credit in the three.js example: “model by [Face Cap](https://www.bannaflak.com/face-cap)”.
- The model is a synthetic CG head (painted texture, Maya-style `lambert5` material), not a photogrammetric scan of a real person.
- three.js itself is MIT. However, the project's media-license audit ([issue #23089](https://github.com/mrdoob/three.js/issues/23089)) lists `facecap.glb` as **missing a dedicated media license**, with attribution only. It was included here for research and demonstration with that attribution. If you redistribute it or use it commercially, verify the terms with the Face Cap author (Bannaflak / Niels Johansen).

## avaturn.glb / avatarsdk.glb

- Source: [met4citizen/TalkingHead](https://github.com/met4citizen/TalkingHead) (`avatars/avaturn.glb`, `avatars/avatarsdk.glb`). The TalkingHead repository is MIT-licensed.
- The avatars were produced with the Avaturn and AvatarSDK services. Their original service terms may impose additional conditions on redistribution or commercial use; check those terms before publishing.
- These are virtual characters; no real-person likeness is intended.

## Mixamo animations

- The gesture group uses eight actions downloaded from [Mixamo](https://www.mixamo.com/) (Adobe): thinking, wave, pointing, talking, arguing, idle, idle look-around and a seated idle.
- **Raw FBX/GLB animation files are not included in this repository** and must not be redistributed as standalone assets. They lived only in the gitignored local workspace used to produce the renders.
- Mixamo animations are free to use under Adobe's terms, but those terms do not permit redistributing the raw animation files. The clips and stills in `media/mixamo/` are this project's own renders, distributed as demo media. Check the current Mixamo/Adobe terms before commercial use and credit Mixamo (Adobe).

## Web dependencies

The workbench in `web/` is a React/Vite application. [three.js](https://threejs.org) is installed from npm at version 0.160.0 and bundled by Vite under its MIT license; the license text is copied into the Pages artifact at `THIRD_PARTY_LICENSES/three-LICENSE.txt`. React, Vite, Tailwind CSS, Radix primitives, Motion, TanStack Query, Zod, cmdk, sonner, fuse.js and lucide-react are installed from npm under their respective licenses. These are not model assets.

## Rendered media (`media/`)

The clips, stills, comparison videos, sheets, micro-movement media (`media/move/`), Mixamo gesture/seated media (`media/mixamo/`) and AU × movement media (`media/combo/`) are renders produced by the scripts in this repository. The facial and micro-movement media derive from the models above; the gesture media also derives from the Mixamo animations described above. The neutral stool and floor used for the seated clip are procedural geometry created by this project. The AU × head/gaze pairings are this project's selection of existing FACS prototype and MUMIN-style codes, not a third-party dataset. All media is distributed as a research/demo artifact together with this notice. If a rights holder objects, open an issue and the affected files will be removed.

## Research sources

- **CASME II objective classes** — Wang et al. (2017), arXiv:1708.07549. Only published AU class definitions are reproduced; no CASME II videos or images are included or redistributed.
- **FACS / EMFACS** — Ekman & Friesen. Prototype AU combinations.
- **MELAB simplified guide** — <http://melab.psych.ac.cn/en/au.html>. Used as a comparison source; no page text is reproduced beyond short AU/emotion facts.
- **ARKit blendshapes** — Apple `ARFaceAnchor.BlendShapeLocation` documentation. Movement descriptors only; no emotion labels.
- **MA-52** — Guo et al. (2024), IEEE TCSVT, arXiv:2403.05234. Only the published taxonomy (7 body-level / 52 action-level labels) is used as an external coding reference. The dataset is application-based, non-commercial research only; no MA-52 video, frame or annotation file is included.
- **iMiGUE** — Liu et al. (2021), CVPR. Cited as related micro-gesture research; no dataset media is redistributed.
- **SMG** — Chen et al. (2023), IJCV. Cited as related micro-gesture research; no dataset media is redistributed.
- **MUMIN** — Allwood et al. (2007), *Language Resources and Evaluation*. Head/gaze coding values used as labels; no corpus media is redistributed.
- **McNeill gesture types and phases** — cited as a coding vocabulary; no third-party media is included.
- **Mixamo** — <https://www.mixamo.com/> (Adobe). Eight reference animations were retargeted; no raw animation files are redistributed.

## What this is not

This is not a lie detector, diagnostic tool, surveillance system, or a claim that a single AU identifies an emotion. All faces are synthetic. See the limitations in the READMEs.
