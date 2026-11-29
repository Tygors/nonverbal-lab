import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import combos_data as CD

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EMO_EN = {
    "happiness": "Happiness", "surprise": "Surprise", "sadness": "Sadness",
    "fear": "Fear", "anger": "Anger", "disgust": "Disgust",
    "negative": "Negative / repression",
}
SRC_EN = {
    "casme2": "CASME II objective classes",
    "melab": "MELAB simplified guide",
    "facs": "FACS/EMFACS prototype",
}
SRC_ZH = {"casme2": "CASME II", "melab": "MELAB 指南", "facs": "FACS 原型"}

# CASME II combo -> (class, n)
casme_meta = {}
for emo, (cls, n, combos) in CD.CASME2.items():
    for c in combos:
        casme_meta[c] = (cls, n)

rows = []
for c in CD.COMBOS:
    w = CD.resolve(c["combo"])
    rendered = w is not None
    if c["source"] == "casme2":
        cls, n = casme_meta.get(c["combo"], ("?", 0))
        note_zh = f"CASME II {cls} 类 · 该组 {n} 例"
        note_en = f"CASME II class {cls} · {n} samples in this class"
        if not rendered:
            note_zh += " · 无鼻翼键，无法复刻"
            note_en += " · no nostril blendshapes; not renderable"
    elif c["source"] == "melab":
        note_zh = "MELAB 简化指南"
        note_en = "MELAB simplified coding guide"
    else:
        note_zh = "FACS/EMFACS 原型（组合随手册略有出入）"
        note_en = "FACS/EMFACS prototype (sets vary slightly by coding manual)"
    rows.append({
        "emotion": c["emotion"], "emotionZh": CD.EMOTION_ZH[c["emotion"]], "emotionEn": EMO_EN[c["emotion"]],
        "source": c["source"], "sourceZh": SRC_ZH[c["source"]], "sourceEn": SRC_EN[c["source"]],
        "combo": c["combo"], "slug": CD.slug(c),
        "noteZh": note_zh, "noteEn": note_en,
        "rendered": rendered, "auKeys": w,
    })

order = {e: i for i, e in enumerate(CD.EMOTION_ORDER)}
src_order = {"casme2": 0, "melab": 1, "facs": 2}
rows.sort(key=lambda r: (order[r["emotion"]], src_order[r["source"]], r["combo"]))
counts = {}
for r in rows:
    if r["rendered"]:
        counts[r["emotion"]] = counts.get(r["emotion"], 0) + 1

data = {
    "title": "Nonverbal Lab", "titleZh": "非言语实验室",
    "intensity": 0.7, "fps": 24, "duration": 1.0,
    "models": [
        {"key": "facecap", "name": "facecap", "capZh": "合成 CG 头 · 52 键", "capEn": "synthetic CG head · 52 keys"},
        {"key": "avaturn", "name": "Avaturn", "capZh": "女 · 72 键", "capEn": "female · 72 keys"},
        {"key": "avatarsdk", "name": "AvatarSDK", "capZh": "男 · 66 键", "capEn": "male · 66 keys"},
    ],
    "emotions": [{"key": e, "zh": CD.EMOTION_ZH[e], "en": EMO_EN[e], "n": counts.get(e, 0)} for e in CD.EMOTION_ORDER],
    "combos": rows,
}
json.dump(data, open(os.path.join(ROOT, "data/combos.json"), "w"), ensure_ascii=False, indent=1)
json.dump(CD.AU_MAP, open(os.path.join(ROOT, "data/au_map.json"), "w"), ensure_ascii=False, indent=1)
print("combos", len(rows), "rendered", sum(1 for r in rows if r["rendered"]))
