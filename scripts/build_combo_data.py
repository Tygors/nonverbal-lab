"""Build data/combo_moves.json from scripts/combo_pairs_data.py."""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combo_pairs_data as CP


def main():
    items = []
    for pair in CP.pairs():
        item = dict(pair)
        item["duration"] = CP.FRAMES / CP.FPS
        item["fps"] = CP.FPS
        item["frames"] = CP.FRAMES
        item["peakFrame"] = CP.STILL_FRAME
        rendered = {}
        for model in CP.MODELS:
            clip = os.path.join(
                ROOT,
                "media/combo/clips",
                model["key"],
                pair["moveSlug"],
                pair["auSlug"] + ".mp4",
            )
            rendered[model["key"]] = bool(pair["support"].get(model["key"])) and os.path.exists(clip)
        item["rendered"] = rendered
        item["show"] = any(rendered.values())
        items.append(item)
    out = {
        "fps": CP.FPS,
        "frames": CP.FRAMES,
        "emotions": CP.emotions(),
        "movements": CP.movements(),
        "models": CP.MODELS,
        "items": items,
    }
    path = os.path.join(ROOT, "data/combo_moves.json")
    with open(path, "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("WROTE", path, len(items))


if __name__ == "__main__":
    main()
