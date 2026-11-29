# References

A short, practical list for anyone extending the atlas. Links are to the original sources.

## Coding systems

- **ARKit `ARFaceAnchor.BlendShapeLocation`** — <https://developer.apple.com/documentation/arkit/arfaceanchor/blendshapelocation>. 52 movement descriptors; no emotion labels. The atlas uses these names as the control layer.
- **Facial Action Coding System (FACS)** — Ekman, P., & Friesen, W. V. (1978). Action Units; the basis for most AU combinations used here.
- **EMFACS** — Ekman & Friesen; emotion-related AU sets. The six “prototype” combinations are a common summary and vary slightly between manuals.

## Micro-expression data and classes

- **CASME II** — Yan et al. (2014), *CASME II: An Improved Spontaneous Micro-Expression Database and the First Comparison with Facial Micro-Expressions*. 247 samples, 200 fps. The atlas uses the AU classes, not the video data.
- **CASME II objective classes** — Wang et al. (2017), *Objective Classes for Micro-Facial Expression Recognition*, arXiv:1708.07549. Seven AU-based classes; the source of the 36 combinations.
- **CAS(ME)²** — Qu et al. (2018), IEEE Transactions on Affective Computing. Long videos with macro- and micro-expressions.
- **CAS(ME)³** — Li et al. Large long-video database with depth, physiology and voice; onset/apex/offset annotations.
- **SAMM / SAMM-LV** — long-video laboratory benchmark.
- **MEVIEW** — in-the-wild micro-expressions from TV poker and interviews; small sample, hard conditions.
- **TriCoME** — Wang et al. (2026), arXiv:2610.23930. Real conversations (Werewolf games), video + audio + text, with context labelled as external stimulus vs internal background.

## Caution

- **Bond & DePaulo (2006)**, *Accuracy of Deception Judgments*, Personality and Social Psychology Review 10(3), 214–234. Meta-analysis: ~54% accuracy; face-only cues add little. Useful as a baseline against “micro-expression lie detection” claims.
- **Ekman's clinical origin** — micro-expressions were first studied in filmed psychiatric interviews; the absence of a micro-expression does not prove that nothing is concealed.

## Visualisation and tooling

- **Micro-Expression Visualization for Empathy** — arXiv:2604.25505. A conceptual framework for overlaying detected micro-expressions during social interaction.
- **MELAB AU guide** — <http://melab.psych.ac.cn/en/au.html>. AU demo videos, FACS descriptions and a simplified AU→emotion table; the table is included here as a comparison source.

## How the atlas uses these

1. ARKit names define the controllable keys.
2. CASME II classes, FACS prototypes and the MELAB guide define the combinations.
3. The three faces test whether a combination survives a change of model.
4. Playback speed and frame stepping make the 0.1–0.5 s scale inspectable.

No claim is made that any combination identifies an emotion, a lie or a clinical state.
