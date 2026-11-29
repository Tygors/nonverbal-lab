"""Re-encode media/_raw into clean clips and stills.

The clips carry no baked-in labels (600×734); titles live on the page. The
three-column comparison reels are built separately by build_compare.py.
"""
from PIL import Image
import os, json, subprocess, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data/combos.json")))
RAW = os.path.join(ROOT, "media/_raw")
CLIPS = os.path.join(ROOT, "media/clips")
STILLS = os.path.join(ROOT, "media/stills")
TMP = os.path.join(ROOT, "media/_tmp")
for d in (CLIPS, STILLS, TMP):
    os.makedirs(d, exist_ok=True)

MODELS = ["facecap", "avaturn", "avatarsdk"]

def expand(d):
    def src(f):
        if f <= 4: return 1
        if 12 <= f <= 18: return 11
        if f == 24: return 23
        return f
    return [os.path.join(d, f"f_{src(f):04d}.png") for f in range(1, 25)]

def encode(model, c):
    src_dir = os.path.join(RAW, model, c["emotion"], c["slug"])
    if not os.path.isdir(src_dir): return False
    frames = expand(src_dir)
    if not all(os.path.exists(p) for p in frames): return False
    tmp = os.path.join(TMP, model, c["slug"]); os.makedirs(tmp, exist_ok=True)
    for i, p in enumerate(frames, 1):
        shutil.copyfile(p, os.path.join(tmp, f"f_{i:04d}.png"))
    out_dir = os.path.join(CLIPS, model, c["emotion"]); os.makedirs(out_dir, exist_ok=True)
    mp4 = os.path.join(out_dir, c["slug"] + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-framerate", "24", "-i", os.path.join(tmp, "f_%04d.png"),
                    "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-preset", "medium", "-movflags", "+faststart", mp4],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    peak = os.path.join(src_dir, "f_0011.png")
    sdir = os.path.join(STILLS, model, c["emotion"]); os.makedirs(sdir, exist_ok=True)
    im = Image.open(peak).convert("RGB")
    w = 480; h = round(im.height * w / im.width)
    im.resize((w, h), Image.LANCZOS).save(os.path.join(sdir, c["slug"] + ".webp"), "WEBP", quality=84, method=6)
    shutil.rmtree(tmp, ignore_errors=True)
    return True

rendered = [c for c in DATA["combos"] if c["rendered"]]
n = 0
for c in rendered:
    for m in MODELS:
        if encode(m, c): n += 1
    print("DONE", c["slug"], flush=True)

shutil.rmtree(TMP, ignore_errors=True)
print("CLIPS", n)
