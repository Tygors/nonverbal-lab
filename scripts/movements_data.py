"""Definitions for the micro-movement atlas (head/gaze + arm/hand safe zone).

Motion is described in semantic channels sampled over normalized time t in [0,1].
The renderer maps channels to bones per model; the page only needs the metadata.
"""

GROUPS = [
    {"key": "head", "zh": "头", "en": "Head"},
    {"key": "gaze", "zh": "视线", "en": "Gaze"},
    {"key": "arm", "zh": "手臂", "en": "Arm"},
    {"key": "hand", "zh": "手指", "en": "Hand"},
]

SOURCES = [
    {"key": "ma52", "zh": "MA-52", "en": "MA-52"},
    {"key": "mumin", "zh": "MUMIN", "en": "MUMIN"},
    {"key": "mcneill", "zh": "McNeill", "en": "McNeill"},
]

MODELS = [
    {"key": "facecap", "zh": "facecap", "en": "facecap", "body": False},
    {"key": "avaturn", "zh": "Avaturn", "en": "Avaturn", "body": True},
    {"key": "avatarsdk", "zh": "AvatarSDK", "en": "AvatarSDK", "body": True},
]

# Bone/object names and per-model sign conventions. Angles are in degrees around
# Blender world axes (X pitch, Y roll/arm-swing, Z yaw/twist). The renderer turns
# these into bone-local rotations against the current parent pose.
MODEL_RIGS = {
    "facecap": {
        "head": "grp_transform",
        "neck": None,
        "eyes": ["grp_eyeLeft", "grp_eyeRight"],
        "blink": ["eyeBlink_L", "eyeBlink_R"],
        "arm": False,
    },
    "avaturn": {
        "head": "Head",
        "neck": "Neck",
        "eyes": ["LeftEye", "RightEye"],
        "blink": ["eyeBlinkLeft", "eyeBlinkRight"],
        "arm": True,
        "side_sign": {"left": 1, "right": -1},
    },
    "avatarsdk": {
        "head": "Head",
        "neck": "Neck1",
        "eyes": ["LeftEye", "RightEye"],
        "blink": ["eyeBlinkLeft", "eyeBlinkRight"],
        "arm": True,
        "side_sign": {"left": 1, "right": -1},
    },
}


def P(*pts):
    return [[float(t), float(v)] for t, v in pts]


MOVES = [
    # ---------- head / gaze: all three models ----------
    {
        "slug": "head_nod", "group": "head", "source": "ma52",
        "labelZh": "点头", "labelEn": "Nod",
        "definitionZh": "一次短促的低头再回位；MA-52 头部动作 B1。",
        "definitionEn": "A short downward head pitch and return; MA-52 head action B1.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "headPitch": P((0, 0), (0.12, -4), (0.32, 18), (0.5, 3), (0.68, -6), (1, 0)),
            "neckShare": 0.35,
        }},
    },
    {
        "slug": "head_nod_double", "group": "head", "source": "ma52",
        "labelZh": "连续点头", "labelEn": "Double nod",
        "definitionZh": "两次连续的上下点头，常见于应答或强调。",
        "definitionEn": "Two consecutive downward nods, common in acknowledgement or emphasis.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "headPitch": P((0, 0), (0.08, -2), (0.2, 12), (0.34, 0), (0.46, -3), (0.6, 11), (0.74, 0), (0.86, -2), (1, 0)),
            "neckShare": 0.35,
        }},
    },
    {
        "slug": "head_shake", "group": "head", "source": "ma52",
        "labelZh": "摇头", "labelEn": "Shake",
        "definitionZh": "头部左右转动两次；MA-52 头部动作 B2。",
        "definitionEn": "Two left-right head turns; MA-52 head action B2.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "headYaw": P((0, 0), (0.12, 0), (0.24, -13), (0.38, 0), (0.52, 13), (0.66, 0), (0.78, -9), (0.9, 0), (1, 0)),
            "neckShare": 0.25,
        }},
    },
    {
        "slug": "head_turn", "group": "head", "source": "ma52",
        "labelZh": "转头", "labelEn": "Turn",
        "definitionZh": "单次把头转向一侧并停留；MA-52 头部动作 B3。",
        "definitionEn": "A single head turn to one side and hold; MA-52 head action B3.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "headYaw": P((0, 0), (0.2, 0), (0.45, 24), (0.7, 24), (1, 0)),
            "neckShare": 0.35,
        }},
    },
    {
        "slug": "head_tilt", "group": "head", "source": "ma52",
        "labelZh": "歪头", "labelEn": "Tilt",
        "definitionZh": "头向肩侧倾斜，区别于转头；MA-52 头部动作 B4。",
        "definitionEn": "Head tips toward the shoulder, distinct from turning; MA-52 head action B4.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "headRoll": P((0, 0), (0.2, 0), (0.45, 16), (0.7, 16), (1, 0)),
            "neckShare": 0.3,
        }},
    },
    {
        "slug": "head_bow", "group": "head", "source": "ma52",
        "labelZh": "低头", "labelEn": "Bow",
        "definitionZh": "缓慢或突然地把头低下；MA-52 头部动作 B5。",
        "definitionEn": "Lower the head slowly or abruptly; MA-52 head action B5.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "headPitch": P((0, 0), (0.25, 0), (0.55, 24), (0.75, 24), (1, 0)),
            "neckShare": 0.4,
        }},
    },
    {
        "slug": "head_up", "group": "head", "source": "ma52",
        "labelZh": "抬头", "labelEn": "Head up",
        "definitionZh": "缓慢或突然地把头抬起；MA-52 头部动作 B6。",
        "definitionEn": "Raise the head slowly or abruptly; MA-52 head action B6.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "headPitch": P((0, 0), (0.2, 0), (0.48, -18), (0.7, -18), (1, 0)),
            "neckShare": 0.3,
        }},
    },
    {
        "slug": "gaze_side", "group": "gaze", "source": "mumin",
        "labelZh": "视线侧移", "labelEn": "Gaze aside",
        "definitionZh": "眼珠转向一侧，头部只轻微跟随；MUMIN 视线方向。",
        "definitionEn": "Eyes shift to one side with only a slight head follow; MUMIN gaze direction.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "gazeYaw": P((0, 0), (0.18, 0), (0.42, 20), (0.68, 20), (1, 0)),
            "headYaw": P((0, 0), (0.18, 0), (0.42, 5), (0.68, 5), (1, 0)),
            "neckShare": 0.2,
        }},
    },
    {
        "slug": "gaze_aversion", "group": "gaze", "source": "mumin",
        "labelZh": "视线回避", "labelEn": "Gaze aversion",
        "definitionZh": "视线移开并略向下，常见于思考、犹豫或规避。",
        "definitionEn": "Gaze moves away and slightly down, often with thinking, hesitation or avoidance.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "gazeYaw": P((0, 0), (0.15, 0), (0.4, 17), (0.7, 15), (1, 0)),
            "gazePitch": P((0, 0), (0.15, 0), (0.4, 11), (0.7, 13), (1, 0)),
            "headYaw": P((0, 0), (0.2, 0), (0.5, 7), (0.7, 6), (1, 0)),
            "neckShare": 0.25,
        }},
    },
    {
        "slug": "gaze_down", "group": "gaze", "source": "mumin",
        "labelZh": "视线下移", "labelEn": "Gaze down",
        "definitionZh": "视线向下，头部基本不动；MUMIN 视线方向。",
        "definitionEn": "Eyes move down while the head stays mostly still; MUMIN gaze direction.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "gazePitch": P((0, 0), (0.2, 0), (0.45, 16), (0.7, 16), (1, 0)),
        }},
    },
    {
        "slug": "blink", "group": "gaze", "source": "mumin",
        "labelZh": "眨眼", "labelEn": "Blink",
        "definitionZh": "一次闭合再睁开；MUMIN 眼部数值。",
        "definitionEn": "One close-and-open; MUMIN eye values.",
        "framing": "close", "support": {"facecap": True, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {}, "channels": {
            "blink": P((0, 0), (0.22, 0), (0.32, 1), (0.44, 1), (0.55, 0), (0.72, 0), (0.8, 0.7), (0.9, 0), (1, 0)),
        }},
    },

    # ---------- arm / hand: avatars only ----------
    {
        "slug": "arm_wave", "group": "arm", "source": "ma52",
        "labelZh": "挥手", "labelEn": "Wave",
        "definitionZh": "一手上举并左右摆动；MA-52 上肢动作 C5。",
        "definitionEn": "One arm raised and swung side to side; MA-52 upper-limb action C5.",
        "framing": "waist", "support": {"facecap": False, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {"armLower": 62, "side": "right"}, "channels": {
            "armAbduct": P((0, 0), (0.12, 0), (0.3, 72), (0.78, 72), (0.94, 0), (1, 0)),
            "armRaise": P((0, 0), (0.3, 10), (0.78, 10), (1, 0)),
            "elbowBend": P((0, 10), (0.3, 62), (0.42, 80), (0.55, 58), (0.68, 80), (0.8, 62), (0.94, 10), (1, 10)),
            "wristRoll": P((0, 0), (0.3, 65), (0.78, 65), (0.94, 0), (1, 0)),
        }},
    },
    {
        "slug": "arm_reach", "group": "arm", "source": "ma52",
        "labelZh": "前伸", "labelEn": "Reach",
        "definitionZh": "手臂向前伸出；MA-52 上肢动作 C4。",
        "definitionEn": "Extend the arm forward; MA-52 upper-limb action C4.",
        "framing": "waist", "support": {"facecap": False, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {"armLower": 62, "side": "right"}, "channels": {
            "armRaise": P((0, 0), (0.18, 0), (0.45, 60), (0.68, 60), (1, 0)),
            "armAbduct": P((0, 0), (0.3, 35), (0.68, 35), (1, 0)),
            "elbowFwd": P((0, 0), (0.3, 20), (0.68, 20), (1, 0)),
        }},
    },
    {
        "slug": "arm_retract", "group": "arm", "source": "ma52",
        "labelZh": "收臂", "labelEn": "Retract",
        "definitionZh": "手臂伸出后收回；MA-52 上肢动作 C10。",
        "definitionEn": "Extend and then retract the arm; MA-52 upper-limb action C10.",
        "framing": "waist", "support": {"facecap": False, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {"armLower": 62, "side": "right"}, "channels": {
            "armRaise": P((0, 0), (0.12, 0), (0.34, 60), (0.58, 60), (0.86, 0), (1, 0)),
            "armAbduct": P((0, 0), (0.34, 30), (0.58, 30), (1, 0)),
            "elbowBend": P((0, 0), (0.34, 0), (0.58, 25), (0.76, 55), (1, 0)),
        }},
    },
    {
        "slug": "hand_palm_up", "group": "hand", "source": "ma52",
        "labelZh": "摊手", "labelEn": "Palm up",
        "definitionZh": "手掌摊开、掌心向上；MA-52 上肢动作 C7。",
        "definitionEn": "Open the hand with the palm facing up; MA-52 upper-limb action C7.",
        "framing": "waist", "support": {"facecap": False, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {"armLower": 62, "side": "right"}, "channels": {
            "armRaise": P((0, 0), (0.2, 0), (0.45, 30), (0.7, 30), (1, 0)),
            "armAbduct": P((0, 0), (0.45, 30), (0.7, 30), (1, 0)),
            "elbowBend": P((0, 0), (0.3, 45), (0.7, 68), (1, 0)),
            "wristRoll": P((0, 0), (0.3, 55), (0.7, 95), (1, 0)),
        }},
    },
    {
        "slug": "hand_fist", "group": "hand", "source": "ma52",
        "labelZh": "握拳", "labelEn": "Fist",
        "definitionZh": "手指弯曲握成拳；MA-52 上肢动作 C12。",
        "definitionEn": "Curl the fingers into a fist; MA-52 upper-limb action C12.",
        "framing": "waist", "support": {"facecap": False, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {"armLower": 62, "side": "right"}, "channels": {
            "armRaise": P((0, 0), (0.2, 0), (0.4, 30), (0.7, 30), (1, 0)),
            "armAbduct": P((0, 0), (0.4, 30), (0.7, 30), (1, 0)),
            "elbowBend": P((0, 0), (0.3, 50), (0.7, 68), (1, 0)),
            "fingerCurl": P((0, 0), (0.2, 0), (0.42, 0.7), (0.7, 0.7), (1, 0)),
            "thumbCurl": P((0, 0), (0.2, 0), (0.42, 0.45), (0.7, 0.45), (1, 0)),
        }},
    },
    {
        "slug": "hand_finger_tick", "group": "hand", "source": "ma52",
        "labelZh": "手指轻点", "labelEn": "Finger tick",
        "definitionZh": "单根手指小幅度屈伸；MA-52 上肢动作 C2。",
        "definitionEn": "One finger flexes and extends slightly; MA-52 upper-limb action C2.",
        "framing": "waist", "support": {"facecap": False, "avaturn": True, "avatarsdk": True},
        "spec": {"base": {"armLower": 62, "side": "right"}, "channels": {
            "armRaise": P((0, 0), (0.2, 0), (0.4, 30), (0.7, 30), (1, 0)),
            "armAbduct": P((0, 0), (0.4, 30), (0.7, 30), (1, 0)),
            "elbowBend": P((0, 0), (0.3, 50), (0.7, 68), (1, 0)),
            "indexCurl": P((0, 0), (0.25, 0), (0.4, 0.55), (0.55, 0.1), (0.7, 0.55), (0.85, 0), (1, 0)),
        }},
    },
]


def sample(pts, t):
    """Sample [[t,value],...] at t with smoothstep between points."""
    if not isinstance(pts, list) or not pts:
        return float(pts or 0)
    if t <= pts[0][0]:
        return pts[0][1]
    if t >= pts[-1][0]:
        return pts[-1][1]
    for i in range(1, len(pts)):
        t0, v0 = pts[i - 1]
        t1, v1 = pts[i]
        if t <= t1:
            u = 0.0 if t1 == t0 else (t - t0) / (t1 - t0)
            u = u * u * (3 - 2 * u)
            return v0 + (v1 - v0) * u
    return pts[-1][1]


def peak_frame(move, n=24):
    score_best, frame_best = -1.0, max(1, n // 2)
    for f in range(1, n + 1):
        t = (f - 1) / (n - 1)
        score = 0.0
        for k, v in move["spec"]["channels"].items():
            if isinstance(v, list):
                score += abs(sample(v, t))
        if score > score_best:
            score_best, frame_best = score, f
    return frame_best
