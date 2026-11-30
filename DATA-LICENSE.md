# Data license

The contents of `data/` (`combos.json`, `au_map.json`, `movements.json`, `mixamo.json`, `combo_moves.json`) and the combination/movement tables in this repository are released under the **Creative Commons Attribution 4.0 International (CC BY 4.0)** license.

You may share and adapt the data for any purpose, including commercial use, provided you give appropriate credit, link to the license, and indicate if changes were made.

License text: <https://creativecommons.org/licenses/by/4.0/>

## Attribution

Please credit this repository and the original coding sources:

- **CASME II objective classes** — Wang, S.-J., Yan, W.-J., Li, X., Zhao, G., Zhou, C.-G., Fu, X., Su, Y., & Chen, Y.-H. *Objective Classes for Micro-Facial Expression Recognition*. arXiv:1708.07549 (2017). The AU-class tables are reproduced here as facts; no CASME II video or image data is included.
- **FACS / EMFACS** — Ekman, P., & Friesen, W. V. *Facial Action Coding System*. The six prototype combinations are a common summary; exact sets vary by coding manual.
- **MELAB simplified guide** — <http://melab.psych.ac.cn/en/au.html>. Used as a comparison source for the AU→emotion table; not treated as ground truth.
- **MA-52 micro-actions** — Guo, D., Li, K., Hu, B., Zhang, Y., & Wang, M. *Benchmarking Micro-action Recognition: Dataset, Methods, and Applications*. IEEE TCSVT 34(7):6238–6252 (2024), arXiv:2403.05234. Only the published 7 body-level / 52 action-level taxonomy is used as an external coding reference; no MA-52 media or annotations are included.
- **MUMIN** — Allwood, J., Cerrato, L., Jokinen, K., Navarretta, C., & Paggio, P. *The MUMIN coding scheme for the annotation of feedback, turn management and sequencing phenomena*. Language Resources and Evaluation 41:273–287 (2007). Used as a head/gaze coding vocabulary.
- **McNeill gesture types and phases** — McNeill, D. *Hand and Mind* (1992) and related work. Used as a gesture-type/phrase vocabulary for the arm/hand movements.
- **Mixamo (Adobe)** — <https://www.mixamo.com/>. Source of the eight reference animations for the gesture and seated group. Only action names, durations and group labels are recorded in `mixamo.json`; no animation data is included.
- **AU × movement pairing** — the 12 combinations in `combo_moves.json` pair the FACS prototype AU sets above with MUMIN-style head/gaze actions. The pairing is this project's selection, not a published joint coding standard.

## What is not licensed here

- The 3D model files in `assets/` are third-party assets; see [NOTICE.md](NOTICE.md).
- The rendered demo media in `media/` is distributed with this repository as a demonstration; it is a derivative of those third-party models and, for `media/mixamo/`, of the Mixamo animations.
- Raw Mixamo FBX/GLB animation files are not included and may not be redistributed as standalone assets; check Adobe's current terms.
- CASME II raw videos and images are not included and may not be redistributed; access requires the dataset's academic license.
- MA-52, iMiGUE and SMG videos, frames and annotation files are not included and may not be redistributed; access requires their dataset agreements.
