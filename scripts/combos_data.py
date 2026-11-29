# 三套来源的 AU 组合，按情绪归类
# CASME2: Wang et al. 2017, Objective Classes (Table 2)
# MELAB: 中科院心理所简化 AU→情绪指南
# FACS: Ekman/EMFACS 七种基本情绪原型（具体组合随编码手册略有出入）

AU_MAP = {
    "AU1":  {"browInnerUp": 1.0},
    "AU2":  {"browOuterUp_L": 1.0, "browOuterUp_R": 1.0},
    "AU4":  {"browDown_L": 1.0, "browDown_R": 1.0},
    "AU5":  {"eyeWide_L": 1.0, "eyeWide_R": 1.0},
    "AU6":  {"cheekSquint_L": 1.0, "cheekSquint_R": 1.0},
    "AU7":  {"eyeSquint_L": 1.0, "eyeSquint_R": 1.0},
    "AU9":  {"noseSneer_L": 1.0, "noseSneer_R": 1.0},
    "AU10": {"mouthUpperUp_L": 1.0, "mouthUpperUp_R": 1.0},
    "AU12": {"mouthSmile_L": 1.0, "mouthSmile_R": 1.0},
    "AU15": {"mouthFrown_L": 1.0, "mouthFrown_R": 1.0},
    "AU16": {"mouthLowerDown_L": 1.0, "mouthLowerDown_R": 1.0},
    "AU17": {"mouthShrugLower": 1.0},
    "AU20": {"mouthStretch_L": 1.0, "mouthStretch_R": 1.0},
    "AU22": {"mouthFunnel": 1.0},
    "AU23": {"mouthPress_L": 0.8, "mouthPress_R": 0.8, "mouthShrugUpper": 0.6},
    "AU24": {"mouthPress_L": 1.0, "mouthPress_R": 1.0},
    "AU25": {"jawOpen": 0.10},
    "AU26": {"jawOpen": 1.0},
    "AU27": {"jawOpen": 0.70, "mouthStretch_L": 0.45, "mouthStretch_R": 0.45},
    "AU28": {"mouthRollLower": 1.0},
    "AU43": {"eyeBlink_L": 1.0, "eyeBlink_R": 1.0},
    "AU38": None,
    "AU40": None,
}

EMOTION_ORDER = ["happiness", "surprise", "sadness", "fear", "anger", "disgust", "negative"]
EMOTION_ZH = {
    "happiness": "高兴", "surprise": "惊讶", "sadness": "悲伤",
    "fear": "害怕", "anger": "生气", "disgust": "厌恶", "negative": "负性/压抑",
}

# (emotion, source, combo, note)
COMBOS = []
def add(emo, src, combo, note):
    COMBOS.append({"emotion": emo, "source": src, "combo": combo, "note": note})

CASME2 = {
    "happiness": ("I", 25, ["AU6", "AU12", "AU6+12", "AU6+7+12", "AU7+12"]),
    "surprise": ("II", 15, ["AU1+2", "AU5", "AU25", "AU1+2+25", "AU25+26", "AU5+24"]),
    "negative": ("III", 99, ["AU23", "AU4", "AU4+7", "AU4+5", "AU4+5+7", "AU17+24", "AU4+6+7", "AU4+38"]),
    "disgust": ("IV", 26, ["AU10", "AU9", "AU4+9", "AU4+40", "AU4+5+40", "AU4+7+9", "AU4+9+17", "AU4+7+10", "AU4+5+7+9", "AU7+10"]),
    "sadness": ("V", 20, ["AU1", "AU15", "AU1+4", "AU6+15", "AU15+17"]),
    "fear": ("VI", 1, ["AU1+2+4", "AU20"]),
}
for emo, (cls, n, combos) in CASME2.items():
    for c in combos:
        note = f"CASME II {cls} 类 · 该组 {n} 例" + (" · 无鼻翼键，无法复刻" if ("38" in c or "40" in c) else "")
        add(emo, "casme2", c, note)

MELAB = {
    "happiness": ["AU12", "AU6", "AU28"],
    "surprise": ["AU2"],
    "negative": ["AU4"],
    "anger": ["AU16", "AU22", "AU23"],
    "fear": ["AU1+4+5+25"],
    "disgust": ["AU7", "AU24"],
    "sadness": ["AU4+5", "AU43"],
}
for emo, combos in MELAB.items():
    for c in combos:
        add(emo, "melab", c, "MELAB 简化指南")

FACS = {
    "happiness": ["AU6+12"],
    "surprise": ["AU1+2+5+26"],
    "anger": ["AU4+5+7+23"],
    "disgust": ["AU9+15+16"],
    "sadness": ["AU1+4+15"],
    "fear": ["AU1+2+4+5+7+20+26"],
}
for emo, combos in FACS.items():
    for c in combos:
        add(emo, "facs", c, "FACS/EMFACS 原型（Ekman 体系，组合随手册略有出入）")

def resolve(combo):
    """返回合并后的 shape key 权重；任一 AU 无映射则返回 None。"""
    out = {}
    for raw in combo.split("+"):
        au = raw if raw.startswith("AU") else "AU" + raw
        mp = AU_MAP.get(au)
        if mp is None:
            return None
        for k, v in mp.items():
            out[k] = max(out.get(k, 0.0), v)
    return out

def slug(c):
    return f"{c['source']}_{c['combo']}"
