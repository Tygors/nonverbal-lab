"""Build data/mixamo.json from scripts/mixamo_data.py."""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mixamo_data as MX


def validate(m):
    slug = m["slug"]
    if m["group"] not in {g["key"] for g in MX.GROUPS}:
        raise ValueError(f"{slug}: unknown group {m['group']}")
    if m["source"] not in {s["key"] for s in MX.SOURCES}:
        raise ValueError(f"{slug}: unknown source {m['source']}")
    if not 1 <= m["stillFrame"] <= MX.FRAMES:
        raise ValueError(f"{slug}: stillFrame outside 1..{MX.FRAMES}")
    if m["nativeFrames"] < MX.FRAMES:
        raise ValueError(f"{slug}: native clip shorter than the excerpt")


def main():
    items = []
    for m in MX.MOVES:
        validate(m)
        item = dict(m)
        item["fps"] = MX.FPS
        item["frames"] = MX.FRAMES
        item["duration"] = round(MX.FRAMES / MX.FPS, 2)
        item["nativeDuration"] = round(m["nativeFrames"] / MX.FPS, 2)
        rendered = {}
        for model in MX.MODELS:
            clip = os.path.join(
                ROOT, "media/mixamo/clips", model["key"], m["slug"] + ".mp4"
            )
            rendered[model["key"]] = os.path.exists(clip)
        item["rendered"] = rendered
        item["show"] = any(rendered.values())
        items.append(item)
    out = {
        "fps": MX.FPS,
        "frames": MX.FRAMES,
        "groups": MX.GROUPS,
        "sources": MX.SOURCES,
        "models": MX.MODELS,
        "items": items,
    }
    path = os.path.join(ROOT, "data/mixamo.json")
    with open(path, "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("WROTE", path, len(items))


if __name__ == "__main__":
    main()
