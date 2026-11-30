"""Definitions for the AU x head/gaze movement atlas.

The facial weights come from data/combos.json (FACS prototypes); the head and
gaze motion comes from scripts/movements_data.py. Both are rendered on one
timeline by scripts/render_move.py --combo.
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import movements_data as MD

COMBOS = {c["slug"]: c for c in json.load(open(os.path.join(ROOT, "data/combos.json")))["combos"]}
MOVES = {m["slug"]: m for m in MD.MOVES}

AU_SLUGS = [
    "facs_AU6+12",
    "facs_AU1+2+5+26",
    "facs_AU1+4+15",
    "facs_AU4+5+7+23",
]
MOVE_SLUGS = ["head_nod", "head_tilt", "gaze_aversion"]

MODELS = [
    {"key": "facecap", "name": "facecap"},
    {"key": "avaturn", "name": "Avaturn"},
    {"key": "avatarsdk", "name": "AvatarSDK"},
]

FPS = 24
FRAMES = 24
INTENSITY = 0.70
STILL_FRAME = 12


def emotions():
    out = []
    for slug in AU_SLUGS:
        c = COMBOS[slug]
        if not any(e["key"] == c["emotion"] for e in out):
            out.append({"key": c["emotion"], "zh": c["emotionZh"], "en": c["emotionEn"]})
    return out


def movements():
    return [
        {
            "key": slug,
            "zh": MOVES[slug]["labelZh"],
            "en": MOVES[slug]["labelEn"],
            "group": MOVES[slug]["group"],
        }
        for slug in MOVE_SLUGS
    ]


def pairs():
    out = []
    for au_slug in AU_SLUGS:
        c = COMBOS[au_slug]
        for move_slug in MOVE_SLUGS:
            m = MOVES[move_slug]
            out.append(
                {
                    "slug": au_slug + "__" + move_slug,
                    "auSlug": au_slug,
                    "moveSlug": move_slug,
                    "auCombo": c["combo"],
                    "source": c["source"],
                    "sourceZh": c["sourceZh"],
                    "sourceEn": c["sourceEn"],
                    "emotion": c["emotion"],
                    "emotionZh": c["emotionZh"],
                    "emotionEn": c["emotionEn"],
                    "group": m["group"],
                    "labelZh": c["combo"] + " × " + m["labelZh"],
                    "labelEn": c["combo"] + " × " + m["labelEn"],
                    "definitionZh": m["definitionZh"],
                    "definitionEn": m["definitionEn"],
                    "support": {model["key"]: bool(m["support"].get(model["key"])) for model in MODELS},
                    "framing": m.get("framing", "close"),
                }
            )
    return out
