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

## Vendored three.js

The live 3D viewer uses a vendored copy of [three.js](https://threejs.org) r160 under `assets/vendor/` (MIT; see `assets/vendor/LICENSE`). It is not part of the model assets and is covered by its own MIT license.

## Rendered media (`media/`)

The clips, stills, comparison videos and sheets are renders of the models above, produced by the scripts in this repository. They are distributed as a research/demo artifact together with this notice. If a rights holder objects, open an issue and the affected files will be removed.

## Research sources

- **CASME II objective classes** — Wang et al. (2017), arXiv:1708.07549. Only published AU class definitions are reproduced; no CASME II videos or images are included or redistributed.
- **FACS / EMFACS** — Ekman & Friesen. Prototype AU combinations.
- **MELAB simplified guide** — <http://melab.psych.ac.cn/en/au.html>. Used as a comparison source; no page text is reproduced beyond short AU/emotion facts.
- **ARKit blendshapes** — Apple `ARFaceAnchor.BlendShapeLocation` documentation. Movement descriptors only; no emotion labels.

## What this is not

This is not a lie detector, diagnostic tool, surveillance system, or a claim that a single AU identifies an emotion. All faces are synthetic. See the limitations in the READMEs.
