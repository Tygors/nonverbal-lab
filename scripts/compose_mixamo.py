"""Encode rendered Mixamo frames into clips and stills."""

import os
import subprocess
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mixamo_data as MX

RAW = os.path.join(ROOT, "media/_raw_mixamo")
OUT = os.path.join(ROOT, "media/mixamo")


def run(cmd):
    subprocess.run(cmd, check=True)


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    made = 0
    for model in MX.MODELS:
        tag = model["key"]
        for move in MX.MOVES:
            if only and move["slug"] != only:
                continue
            src = os.path.join(RAW, tag, move["slug"])
            frames = [os.path.join(src, f"f_{f:04d}.png") for f in range(1, MX.FRAMES + 1)]
            if not all(os.path.exists(p) for p in frames):
                continue
            clip_dir = os.path.join(OUT, "clips", tag)
            still_dir = os.path.join(OUT, "stills", tag)
            os.makedirs(clip_dir, exist_ok=True)
            os.makedirs(still_dir, exist_ok=True)
            mp4 = os.path.join(clip_dir, move["slug"] + ".mp4")
            run([
                "ffmpeg", "-y", "-loglevel", "error",
                "-framerate", str(MX.FPS), "-i", os.path.join(src, "f_%04d.png"),
                "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2",
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                "-preset", "medium", "-movflags", "+faststart", mp4,
            ])
            peak = os.path.join(src, f"f_{move['stillFrame']:04d}.png")
            webp = os.path.join(still_dir, move["slug"] + ".webp")
            im = Image.open(peak).convert("RGB")
            w = 480
            h = round(im.height * w / im.width)
            im.resize((w, h), Image.LANCZOS).save(webp, "WEBP", quality=84, method=6)
            made += 1
            print("CLIP", tag, move["slug"], flush=True)
    print("DONE", made)


if __name__ == "__main__":
    main()
