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

## Micro-movement coding and data

The body has no single standard equivalent to FACS. The atlas borrows a taxonomy, not media:

- **MA-52 / micro-actions** — Guo et al. (2024), *Benchmarking Micro-action Recognition: Dataset, Methods, and Applications*, IEEE TCSVT, <https://arxiv.org/abs/2403.05234>. 22,422 clips from 205 participants in face-to-face interviews; 7 body-level labels (body, head, upper limb, lower limb, head-hand, body-hand, leg-hand) and 52 fine-grained actions. Access is application-based, non-commercial research only, no redistribution; this project uses the category names as an external coding reference and renders its own media.
- **iMiGUE / micro-gestures** — Liu et al. (2021), *iMiGUE: An Identity-Free Video Dataset for Micro-Gesture Understanding and Emotion Analysis*, CVPR, <https://openaccess.thecvf.com/content/CVPR2021/html/Liu_iMiGUE_An_Identity-Free_Video_Dataset_for_Micro-Gesture_Understanding_and_Emotion_CVPR_2021_paper.html>. Interview footage with subtle body gestures; research data, not redistributed here.
- **SMG** — Chen et al. (2023), *SMG: A Micro-gesture Dataset Towards Spontaneous Body Gestures for Emotional Stress State Analysis*, IJCV, <https://link.springer.com/article/10.1007/s11263-023-01761-6>. 17 micro-gesture categories, Kinect RGB-depth-skeleton; research use.
- **BAP (Body Action and Posture)** — Dael, Mortillaro & Scherer (2012), *Journal of Nonverbal Behavior* 36:97–121, <https://www.unige.ch/cisa/files/5314/6720/9987/Dael_et_al_2012_-_BAP_Coding_guidelines.pdf>. Describes postures and actions at anatomical, form and functional levels; binary coding, no movement dynamics or finger detail.
- **MUMIN** — Allwood et al. (2007), *The MUMIN coding scheme for the annotation of feedback, turn management and sequencing phenomena*, Language Resources and Evaluation 41:273–287, <https://www.um.edu.mt/library/oar/bitstream/123456789/103919/3/The_MUMIN_coding_scheme_for_the_annotation_of_feedback_in_multimodal_corpora_a_prerequisite_for_behavior_simulation%282007%29.pdf>. Head values include down, down-repeated, back-up, forward, back, side-tilt, side-turn and waggle; gaze direction and eye actions are separate tiers.
- **McNeill / Ekman & Friesen** — gesture types (beat, deictic, iconic, metaphoric) and phases (preparation, stroke, hold, retraction); Ekman & Friesen’s emblems, illustrators, regulators and adaptors. The atlas uses these as labels, not as proof of intent. <http://mcneilllab.uchicago.edu/analyzing-gesture/intro_to_annotation.html>
- **Laban Movement Analysis** — Effort/Shape describes movement quality (direct/indirect, strong/light, sudden/sustained) that BAP does not capture.

**Caution:** the same body movement can serve many functions; none of these codes identifies an emotion, a lie or a clinical state. The atlas is a reference for co-occurrence and timing, not a decoder.

## AU × head/gaze pairings

The combination section pairs four FACS prototype AU sets with three head/gaze actions (nod, tilt, gaze aversion), using the AU combos from the facial atlas and the head/gaze values from MUMIN. The pairing is a design choice for visual comparison, not a published joint coding scheme; it does not imply that the expression and the movement form a recognised emotional display.

## Everyday gesture reference

The Mixamo gesture group fills a different gap from MA-52: it provides recognizable, full-body actions (thinking, greeting, pointing, speech beats, arguing, idle, seated) with natural shoulder and elbow motion, rather than subtle micro-actions coded from interviews. It is a production animation reference, not a research coding scheme. The eight actions are retargeted onto the two avatar rigs; raw FBX files are not redistributed. Mixamo is operated by Adobe — check its current terms before commercial reuse.

## Visualisation and tooling

- **Micro-Expression Visualization for Empathy** — arXiv:2604.25505. A conceptual framework for overlaying detected micro-expressions during social interaction.
- **MELAB AU guide** — <http://melab.psych.ac.cn/en/au.html>. AU demo videos, FACS descriptions and a simplified AU→emotion table; the table is included here as a comparison source.
- **Mixamo** — <https://www.mixamo.com/> (Adobe). Source of the eight retargeted animations; no raw animation files are redistributed.

## How the atlas uses these

1. ARKit names define the controllable keys.
2. CASME II classes, FACS prototypes and the MELAB guide define the combinations.
3. The three faces test whether a combination survives a change of model.
4. Playback speed and frame stepping make the 0.1–0.5 s scale inspectable.

No claim is made that any combination identifies an emotion, a lie or a clinical state.
