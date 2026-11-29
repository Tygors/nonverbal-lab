"""Rebuild the three-column comparison reels with language-neutral overlays."""
from PIL import Image, ImageDraw, ImageFont
import os, json, subprocess, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data/combos.json")))
CLIPS = os.path.join(ROOT, "media/clips")
OUT = os.path.join(ROOT, "media/compare")
TMP = os.path.join(ROOT, "media/_tmp_compare")
os.makedirs(OUT, exist_ok=True)

MODELS = ["facecap", "avaturn", "avatarsdk"]
LABELS = ["facecap", "Avaturn", "AvatarSDK"]
COLORS = [(180, 186, 196), (229, 181, 103), (124, 155, 255)]

def font(cands, size):
    for p in cands:
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except Exception: pass
    return ImageFont.load_default()

MONO = ["/System/Library/Fonts/Menlo.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"]
CJK = ["/System/Library/Fonts/Hiragino Sans GB.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"]
F_H = font(CJK, 16); F_B = font(MONO, 26); F_S = font(CJK, 14)

W, H = 1280, 660
IMW, IMH = 400, 489
XS = [16, 432, 848]
Y = 60
BG = (12, 13, 16); WHITE = (236, 239, 245); GREY = (150, 156, 166)
SRC_COLOR = {"casme2": (110, 139, 255), "melab": (229, 181, 103), "facs": (130, 200, 160)}

def extract(clip, d):
    os.makedirs(d, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-i", clip, "-vsync", "0", os.path.join(d, "f_%04d.png")],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

rendered = [c for c in DATA["combos"] if c["rendered"]]
vids = []
for emo in [e["key"] for e in DATA["emotions"]]:
    items = [c for c in rendered if c["emotion"] == emo]
    if not items: continue
    tmp = os.path.join(TMP, emo); os.makedirs(tmp, exist_ok=True)
    for idx, c in enumerate(items):
        frames = {}
        for m in MODELS:
            clip = os.path.join(CLIPS, m, emo, c["slug"] + ".mp4")
            d = os.path.join(TMP, "f", emo, c["slug"], m)
            extract(clip, d)
            frames[m] = [os.path.join(d, f"f_{i:04d}.png") for i in range(1, 25)]
        for f in range(24):
            canvas = Image.new("RGB", (W, H), BG); dr = ImageDraw.Draw(canvas)
            for j, (lab, col) in enumerate(zip(LABELS, COLORS)):
                dr.text((XS[j] + 4, 24), lab, font=F_H, fill=col)
                im = Image.open(frames[MODELS[j]][f]).convert("RGB").resize((IMW, IMH), Image.LANCZOS)
                canvas.paste(im, (XS[j], Y))
            dr.text((16, 580), c["combo"], font=F_B, fill=SRC_COLOR[c["source"]])
            x = 16 + dr.textlength(c["combo"], font=F_B) + 14
            SRC_SHORT={"casme2":"CASME II","melab":"MELAB","facs":"FACS"}
            dr.text((x, 586), SRC_SHORT[c["source"]], font=F_S, fill=GREY)
            canvas.save(os.path.join(tmp, f"f_{idx*24+f+1:05d}.png"))
    out = os.path.join(OUT, emo + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-framerate", "24", "-i", os.path.join(tmp, "f_%05d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                    "-preset", "medium", "-movflags", "+faststart", out],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.rmtree(tmp, ignore_errors=True)
    vids.append(out)
    print("VIDEO", emo, len(items), flush=True)

lst = os.path.join(TMP, "all.txt"); os.makedirs(TMP, exist_ok=True)
with open(lst, "w") as f:
    for p in vids: f.write(f"file '{p}'\n")
subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                "-movflags", "+faststart", os.path.join(OUT, "all.mp4")],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
shutil.rmtree(TMP, ignore_errors=True)
print("DONE", len(vids))
