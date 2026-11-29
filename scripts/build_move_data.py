"""Build data/movements.json from scripts/movements_data.py."""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import movements_data as MD

STAGE_GROUPS = {"head", "gaze", "arm", "hand", "self"}

KNOWN_CHANNELS = {
    "headPitch", "headYaw", "headRoll", "neckShare",
    "gazeYaw", "gazePitch", "blink",
    "armRaise", "armAbduct", "armTwist", "elbowBend", "wristRoll",
    "fingerCurl", "thumbCurl", "indexCurl",
}


def validate(m):
    slug = m["slug"]
    if m["group"] not in {g["key"] for g in MD.GROUPS}:
        raise ValueError(f"{slug}: unknown group {m['group']}")
    if m["source"] not in {s["key"] for s in MD.SOURCES}:
        raise ValueError(f"{slug}: unknown source {m['source']}")
    for model, ok in m["support"].items():
        if model not in {x["key"] for x in MD.MODELS}:
            raise ValueError(f"{slug}: unknown model {model}")
        if ok and model == "facecap" and m["group"] in {"arm", "hand"}:
            raise ValueError(f"{slug}: facecap cannot support arm/hand")
    for name, pts in m["spec"]["channels"].items():
        if name not in KNOWN_CHANNELS:
            raise ValueError(f"{slug}: unknown channel {name}")
        if not isinstance(pts, list):
            continue
        last = -1.0
        for t, _ in pts:
            if t < 0 or t > 1 or t < last:
                raise ValueError(f"{slug}: channel {name} times must be monotonic in [0,1]")
            last = t


def main():
    items = []
    for m in MD.MOVES:
        validate(m)
        item = dict(m)
        item["duration"] = 1.0
        item["fps"] = 24
        item["peakFrame"] = m.get("peakFrame", MD.peak_frame(m, n=24))
        rendered = {}
        for model in MD.MODELS:
            key = model["key"]
            clip = os.path.join(ROOT, "media/move/clips", key, m["group"], m["slug"] + ".mp4")
            rendered[key] = bool(m["support"].get(key)) and os.path.exists(clip)
        item["rendered"] = rendered
        item["show"] = any(rendered.values()) and m["group"] in STAGE_GROUPS
        items.append(item)
    out = {
        "groups": MD.GROUPS,
        "sources": MD.SOURCES,
        "models": MD.MODELS,
        "items": items,
    }
    path = os.path.join(ROOT, "data/movements.json")
    with open(path, "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("WROTE", path, len(items))


if __name__ == "__main__":
    main()
