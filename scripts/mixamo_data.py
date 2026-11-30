"""Definitions for the public Mixamo gesture group.

The raw Mixamo FBX files are not redistributed (Adobe/Mixamo terms) and live in
the gitignored ``local/experiments/mixamo/`` workspace. This module describes
only the rendered 3-second excerpts. The source column and filenames are kept
so the clips can be reproduced with your own Mixamo download.
"""

FPS = 30
FRAMES = 90  # 3.0 s excerpt from the start of each native clip

MODELS = [
    {"key": "avaturn", "name": "Avaturn"},
    {"key": "avatarsdk", "name": "AvatarSDK"},
]

GROUPS = [
    {"key": "gesture", "zh": "手势", "en": "Gesture"},
    {"key": "speech", "zh": "说话", "en": "Speech"},
    {"key": "baseline", "zh": "基线", "en": "Baseline"},
    {"key": "seated", "zh": "坐姿", "en": "Seated"},
]

SOURCES = [
    {"key": "mixamo", "zh": "Mixamo", "en": "Mixamo"},
]

MOVES = [
    {
        "slug": "thinking",
        "group": "gesture",
        "source": "mixamo",
        "file": "thinking.fbx",
        "labelZh": "思考",
        "labelEn": "Thinking",
        "definitionZh": "手抬到下巴或颈侧，伴随小幅调整；联想 / 评估手势。",
        "definitionEn": "A hand rises to the chin or neck with small adjustments; a thinking / evaluating gesture.",
        "nativeFrames": 128,
        "stillFrame": 60,
    },
    {
        "slug": "wave",
        "group": "gesture",
        "source": "mixamo",
        "file": "wave.fbx",
        "labelZh": "挥手",
        "labelEn": "Wave",
        "definitionZh": "抬起一只手左右挥动，作为招呼。",
        "definitionEn": "One raised hand moves side to side as a greeting.",
        "nativeFrames": 143,
        "stillFrame": 40,
    },
    {
        "slug": "pointing",
        "group": "gesture",
        "source": "mixamo",
        "file": "Pointing.fbx",
        "labelZh": "指向",
        "labelEn": "Point",
        "definitionZh": "右臂前伸，食指指向中等高度的目标。",
        "definitionEn": "The right arm extends and the index finger points to a target at mid-height.",
        "nativeFrames": 142,
        "stillFrame": 60,
    },
    {
        "slug": "talking",
        "group": "speech",
        "source": "mixamo",
        "file": "Talking.fbx",
        "labelZh": "说话手势",
        "labelEn": "Talking",
        "definitionZh": "双手随说话做小幅节拍式动作。",
        "definitionEn": "Both hands move in small beats that accompany speech.",
        "nativeFrames": 309,
        "stillFrame": 45,
    },
    {
        "slug": "arguing",
        "group": "speech",
        "source": "mixamo",
        "file": "Arguing.fbx",
        "labelZh": "争辩",
        "labelEn": "Arguing",
        "definitionZh": "胸 / 脸附近更快、更大的手部动作；争辩式说话手势。",
        "definitionEn": "Larger, faster hand movements near the chest and face; a confrontational speech gesture.",
        "nativeFrames": 625,
        "stillFrame": 45,
    },
    {
        "slug": "idle",
        "group": "baseline",
        "source": "mixamo",
        "file": "idle.fbx",
        "labelZh": "静立",
        "labelEn": "Idle",
        "definitionZh": "放松的站姿基线，伴随轻微重心变化与呼吸。",
        "definitionEn": "A relaxed standing baseline with small weight shifts and breathing.",
        "nativeFrames": 299,
        "stillFrame": 60,
    },
    {
        "slug": "idle_look_around",
        "group": "baseline",
        "source": "mixamo",
        "file": "Idle_LookAround.fbx",
        "labelZh": "环顾",
        "labelEn": "Look around",
        "definitionZh": "身体基本不动，头部左右转动扫视。",
        "definitionEn": "The body stays in place while the head turns to scan the surroundings.",
        "nativeFrames": 191,
        "stillFrame": 45,
    },
    {
        "slug": "sit_idle",
        "group": "seated",
        "source": "mixamo",
        "file": "Sit_Idle.fbx",
        "labelZh": "坐姿静坐",
        "labelEn": "Seated idle",
        "definitionZh": "坐在中性凳子上，双脚落地，双臂放松；凳子和地面由渲染脚本补上。",
        "definitionEn": "Sits on a neutral stool with both feet on the floor and relaxed arms; the stool and floor are added by the renderer.",
        "nativeFrames": 121,
        "stillFrame": 60,
        "seated": True,
    },
]
