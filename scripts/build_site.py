import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data/combos.json")))
combos = json.dumps(DATA["combos"], ensure_ascii=False)
emos = json.dumps(DATA["emotions"], ensure_ascii=False)
models = json.dumps(DATA["models"], ensure_ascii=False)
MDATA = json.load(open(os.path.join(ROOT, "data/movements.json")))
moves = json.dumps(MDATA["items"], ensure_ascii=False)
mgroups = json.dumps(MDATA["groups"], ensure_ascii=False)
msources = json.dumps(MDATA["sources"], ensure_ascii=False)
mmodels = json.dumps(MDATA["models"], ensure_ascii=False)
XDATA = json.load(open(os.path.join(ROOT, "data/mixamo.json")))
xmoves = json.dumps(XDATA["items"], ensure_ascii=False)
xgroups = json.dumps(XDATA["groups"], ensure_ascii=False)
xmodels = json.dumps(XDATA["models"], ensure_ascii=False)
CDATA = json.load(open(os.path.join(ROOT, "data/combo_moves.json")))
citems = json.dumps(CDATA["items"], ensure_ascii=False)
cemos = json.dumps(CDATA["emotions"], ensure_ascii=False)
cmovedefs = json.dumps(CDATA["movements"], ensure_ascii=False)
cmodels = json.dumps(CDATA["models"], ensure_ascii=False)

STR = {
"zh": {
 "brand_sub": "非言语实验室 · v0.4",
 "nav_atlas": "图谱", "nav_moves": "微动作", "nav_mixamo": "动作库", "nav_combo": "AU×动作", "nav_live": "实时", "nav_use": "用法", "nav_contents": "内容", "nav_run": "运行", "nav_extend": "扩展", "nav_license": "许可",
 "eyebrow": "OPEN-SOURCE · 可复现",
 "title_sub": "AU、微表情与微动作图谱",
 "lede": "52 组 AU 组合，来自 <b>CASME II</b>、<b>FACS/EMFACS</b> 和 <b>MELAB</b>；渲染到三张不同的脸上。浏览器里按情绪浏览、三列对比、<b>0.1–1× 调速</b>和逐帧查看。另有 8 个 Mixamo 动作（含坐姿）和 12 组 AU × 头/视线组合。数据、片段、模型和渲染脚本都在仓库里。",
 "stat1": "AU 组合", "stat2": "模型", "stat3": "AU 片段", "stat4": "强度 0–1", "stat5": "Mixamo 动作", "stat6": "AU × 动作",
 "cta_live": "试试实时 3D", "cta_atlas": "浏览图谱", "cta_mixamo": "看 Mixamo 动作", "cta_contents": "仓库里有什么", "cta_extend": "扩展它",
 "use_kicker": "01 / what you can do", "use_title": "拿到之后能做什么",
 "use_sub": "不是论文，是一套可以直接浏览、对比和继续加工的材料。",
 "u1t": "按情绪浏览", "u1d": "按高兴、惊讶、悲伤、害怕、生气、厌恶、负性筛选；也可只看 CASME II、FACS 或 MELAB 来源。",
 "u2t": "三张脸同屏", "u2d": "同一组 AU、同一强度、同一时长，facecap / Avaturn / AvatarSDK 三列同步播放，直接看跨模型差异。",
 "u3t": "慢放与逐帧", "u3d": "0.1–1× 调速、单帧前进/后退、统一时间轴。微表情只有 0.1–0.5 秒，这一层是必要的。",
 "u4t": "直接复用", "u4d": "组合数据是 JSON；渲染用 Blender，合成用 ffmpeg；页面由 Python 生成。可以接自己的模型或编码。",
 "roadmap": "下一步：把 AU 与微动作放到同一条时间轴，并为自触、抱臂和坐姿过渡补 IK 与场景。",
 "live_kicker": "02 / live 3d · intensity", "live_title": "实时调强度",
 "live_sub": "模型在浏览器里实时改 blendshape。选组合，拖强度滑杆 0–1；Pulse 会走一遍 1 秒的起落。头、颈、视线滑杆直接转骨架。首次加载 avatar 需要几秒。",
 "live_model": "模型", "live_combo": "组合", "live_intensity": "强度", "live_pulse": "Pulse 1 秒", "live_reset": "归零",
 "live_head": "头 / 颈", "live_gaze": "视线", "live_yaw": "左右", "live_pitch": "上下", "live_pose_reset": "姿态归零",
 "live_loading": "加载模型…", "live_ready": "就绪", "live_error": "模型加载失败，请检查网络或 assets/ 路径",
 "hero_cap": "Avaturn · 高兴", "license_title": "许可", "live_badge": "实时 · WEBGL", "live_hint": "拖动旋转", "live_note": "实时权重直接改 GLB 的 morph target；强度 0–1 连续。头颈与视线转 Mixamo 骨骼（facecap 只有头，眼睛单独转）。Pulse 只演示起落，不改变你的目标强度。",
 "moves_kicker": "04 / micro-movements", "moves_title": "微动作图谱",
 "moves_sub": "17 条微动作、45 段片段：头/视线 11 条（三模型）+ 手臂/手指 6 条（两套 avatar）；1 秒循环、0.1–1× 调速、逐帧。",
 "mg_all": "全部", "mg_head": "头", "mg_gaze": "视线", "mg_arm": "手臂", "mg_hand": "手指",
 "m_src": "来源", "m_view": "视图", "m_clip": "动画", "m_still": "静帧", "m_no_body": "此模型只有头，无身体/手", "m_missing": "尚未渲染",
 "m_replay": "重播本行", "m_copy": "复制本行链接", "m_one_sec": "1 秒 · 24fps", "m_peak": "峰值帧",
 "mx_kicker": "05 / mixamo gestures", "mx_title": "Mixamo 动作库",
 "mx_sub": "7 个站立动作 + 1 个坐姿基线（中性凳子、双脚落地），从 Mixamo 骨架重定向到两套 avatar；30fps、每段 3 秒、全身机位、单次播放（可重播）。原始 FBX 不入库，许可见 NOTICE.md。",
 "mx_replay_all": "重播全部", "mx_excerpt": "3 秒节选", "mx_fps": "30fps · 3s", "mx_native": "原片", "mx_sec": "秒", "mx_missing": "尚未渲染",
 "combo_kicker": "06 / au × movement", "combo_title": "AU × 微动作",
 "combo_sub": "4 个 FACS 原型 × 3 个头/视线动作，三模型同一时间轴：表情 morph 与头/视线骨骼一起渲染，1 秒循环。组合是可视化，不是情绪判断。",
 "c_au": "表情", "c_move": "动作",
 "lab_kicker": "03 / the atlas", "lab_title": "52 组 · 三张脸 · 可调速",
 "lab_sub": "选情绪或来源；下方三列同步。底部播放条控制速度、帧和时间轴；点卡片放大。",
 "f_src": "来源", "f_view": "视图", "f_all": "全部", "f_video": "动画", "f_still": "静帧", "f_random": "随机一组", "f_copy": "复制当前链接",
 "reel_open": "单独打开 →",
 "contents_kicker": "07 / what's inside", "contents_title": "仓库内容",
 "contents_sub": "演示媒体已经包含；模型文件也在 assets/，可以直接重渲。",
 "th_path": "路径", "th_desc": "内容",
 "c1d": "55 条组合记录（52 条可渲），中英字段、AU 键、来源、备注。",
 "c2d": "AU → ARKit 键的映射与相对权重。",
 "c3d": "156 段 1 秒 MP4（600×734，无烧字），按模型/情绪分目录。",
 "c4d": "峰值帧 WebP，用作静帧和视频封面。",
 "c5d": "7 个情绪的三列对比视频 + all.mp4。",
 "c6d": "两套 avatar 的基础键静帧与联系表。",
 "c7d": "数据生成、渲染、合成、建站脚本，含 Mixamo 重定向。",
 "c8d": "三套 GLB、贴图，以及 vendor 的 three.js；来源见 NOTICE.md。",
 "c9d": "8 个 Mixamo 动作 × 2 套 avatar，30fps、3 秒节选、600×734；坐姿带中性凳子与地面，原始 FBX 不入库。",
 "c10d": "Mixamo 动作清单、分组、原片长度与节选长度。",
 "c11d": "4 个 FACS 原型 × 3 个头/视线动作 × 3 模型，1 秒 MP4 与静帧。",
 "c12d": "12 组 AU × 动作组合的数据记录、支持矩阵与峰值帧。",
 "run_kicker": "08 / run it", "run_title": "怎么跑",
 "run_sub": "页面不需要构建；Live 3D 需要本地服务器或 Pages（浏览器不允许 file:// 加载模块）。重新渲染需要 Blender 5.x、Python 3 和 ffmpeg。",
 "run_page": "预览页面", "run_build": "重新生成页面", "run_render": "重新渲染（示例）",
 "ext_kicker": "09 / extend it", "ext_title": "怎么加东西",
 "x1t": "加一个模型", "x1d": "放入带 ARKit/OCulus 命名的 GLB，登记到脚本；键名同时支持 <code>mouthSmile_L</code> 与 <code>mouthSmileLeft</code> 两种写法。表情键分散在多个网格时会自动跨网格同步。",
 "x2t": "加一套编码", "x2d": "在 <code>data/combos.json</code> 增加 source / combo / noteZh / noteEn，重渲后页面会自动出现。当前 3 个不可渲组合（含 AU38/40）会在数据里标 <code>rendered:false</code>。",
 "schema": "数据形状",
 "notes_kicker": "10 / notes", "notes_title": "使用前知道这几件事",
 "n1": "三张脸都是合成/虚拟角色，不对应真实人物。",
 "n2": "强度统一 0.7、1 秒放慢；真实微表情约 0.1–0.3、0.1–0.5 秒。",
 "n3": "这是编码可视化，不是测谎器或诊断工具；Bond & DePaulo (2006) 的 54% 是常用基线。",
 "n4": "模型与媒体许可见 <code>NOTICE.md</code>；商用前请自行核对。",
 "license_text": "代码 MIT；数据 CC BY 4.0；演示媒体随仓库分发。第三方模型与 Mixamo 动画来源和限制见 <code>NOTICE.md</code>。来源：CASME II objective classes（Wang et al., 2017）；FACS/EMFACS（Ekman &amp; Friesen）；MELAB 简化指南；Mixamo（Adobe）。",
 "footer1": "Nonverbal Lab · v0.4 · 2026-11",
 "footer2": "代码 MIT · 数据 CC BY 4.0 · 演示媒体随仓库分发 · 模型来源见 NOTICE.md",
 "pb_play": "暂停", "pb_pause": "播放", "pb_prev": "−1 帧", "pb_next": "+1 帧", "pb_speed": "速度", "pb_loop": "循环", "pb_on": "开", "pb_off": "关", "pb_sync": "同步",
 "replay_row": "重播本行", "copy_row": "复制链接", "copied": "链接已复制", "peak": "峰值", "one_sec": "1s", "empty": "这个筛选下没有组合",
},
"en": {
 "brand_sub": "nonverbal lab · v0.4",
 "nav_atlas": "Atlas", "nav_moves": "Moves", "nav_mixamo": "Gestures", "nav_combo": "AU×Moves", "nav_live": "Live", "nav_use": "Use", "nav_contents": "Contents", "nav_run": "Run", "nav_extend": "Extend", "nav_license": "License",
 "eyebrow": "OPEN-SOURCE · REPRODUCIBLE",
 "title_sub": "AU, micro-expression & movement atlas",
 "lede": "52 AU combinations from <b>CASME II</b>, <b>FACS/EMFACS</b> and the <b>MELAB</b> guide, rendered on three different faces. Browse by emotion, compare three models side by side, and scrub from <b>0.1–1×</b> frame by frame. Eight Mixamo actions, including a seated idle, and 12 AU × head/gaze combinations are also in the repo. Data, clips, models and render scripts are all here.",
 "stat1": "AU combinations", "stat2": "faces", "stat3": "AU clips", "stat4": "intensity 0–1", "stat5": "Mixamo actions", "stat6": "AU × moves",
 "cta_live": "Try live 3D", "cta_atlas": "Browse the atlas", "cta_mixamo": "Mixamo gestures", "cta_contents": "What's inside", "cta_extend": "Extend it",
 "use_kicker": "01 / what you can do", "use_title": "What you can do with it",
 "use_sub": "Not a paper — a set of materials you can browse, compare and build on.",
 "u1t": "Browse by emotion", "u1d": "Filter happiness, surprise, sadness, fear, anger, disgust or negative/repression; or show one source: CASME II, FACS or MELAB.",
 "u2t": "Compare three faces", "u2d": "The same AU set, intensity and timing on facecap / Avaturn / AvatarSDK, played in sync so cross-model differences are visible.",
 "u3t": "Slow down, step through", "u3d": "0.1–1× playback, single-frame stepping and a shared timeline. Micro-expressions last 0.1–0.5 s; this layer is the point.",
 "u4t": "Reuse the pipeline", "u4d": "Combination data is JSON; rendering is Blender; compositing is ffmpeg; the page is generated by Python. Plug in your own model or encoding.",
 "roadmap": "Next: put AU and movement on one timeline, and add IK plus scene support for self-touch, crossed arms and seated transitions.",
 "live_kicker": "02 / live 3d · intensity", "live_title": "Adjust intensity live",
 "live_sub": "The model runs in the browser and its blendshapes are updated in real time. Pick a combination, drag intensity from 0–1; Pulse plays a one-second rise and fall. The head, neck and gaze sliders rotate the rig directly. First load of an avatar takes a few seconds.",
 "live_model": "Model", "live_combo": "Combination", "live_intensity": "Intensity", "live_pulse": "Pulse 1s", "live_reset": "Reset",
 "live_head": "Head / neck", "live_gaze": "Gaze", "live_yaw": "Yaw", "live_pitch": "Pitch", "live_pose_reset": "Reset pose",
 "live_loading": "Loading model…", "live_ready": "Ready", "live_error": "Model failed to load — check the network or assets/ path",
 "hero_cap": "Avaturn · happiness", "license_title": "License", "live_badge": "REAL-TIME · WEBGL", "live_hint": "Drag to orbit", "live_note": "Real-time weights write directly into the GLB morph targets; 0–1 continuous. Head, neck and gaze rotate the Mixamo bones (facecap has only a head; its eyes rotate separately). Pulse only demonstrates the rise and fall; it does not change your target intensity.",
 "moves_kicker": "04 / micro-movements", "moves_title": "Micro-movement atlas",
 "moves_sub": "17 movements, 45 clips: 11 head/gaze on all three models and 6 arm/hand on the two avatars; one-second loops, 0.1–1× speed and frame stepping.",
 "mg_all": "All", "mg_head": "Head", "mg_gaze": "Gaze", "mg_arm": "Arm", "mg_hand": "Hand",
 "m_src": "Source", "m_view": "View", "m_clip": "Clips", "m_still": "Stills", "m_no_body": "Head-only model: no body or hands", "m_missing": "Not rendered yet",
 "m_replay": "Replay row", "m_copy": "Copy row link", "m_one_sec": "1 s · 24fps", "m_peak": "Peak frame",
 "mx_kicker": "05 / mixamo gestures", "mx_title": "Mixamo gesture library",
 "mx_sub": "Seven standing actions plus a seated baseline (neutral stool, feet on the floor), retargeted from Mixamo FBX onto both avatars: 30 fps, 3-second excerpts, full-body framing, single playback with replay. Raw FBX files are not redistributed; see NOTICE.md.",
 "mx_replay_all": "Replay all", "mx_excerpt": "3 s excerpt", "mx_fps": "30fps · 3s", "mx_native": "native", "mx_sec": "s", "mx_missing": "Not rendered yet",
 "combo_kicker": "06 / au × movement", "combo_title": "AU × movement",
 "combo_sub": "Four FACS prototypes × three head/gaze actions on all three models: facial morphs and head/gaze bones rendered on one timeline, one-second loops. The pairing is a visualisation, not an emotion judgment.",
 "c_au": "Expression", "c_move": "Movement",
 "lab_kicker": "03 / the atlas", "lab_title": "52 combinations · three faces · adjustable speed",
 "lab_sub": "Pick an emotion or source; the three columns play in sync. The bottom bar controls speed, frames and the shared timeline. Click a card to enlarge.",
 "f_src": "Source", "f_view": "View", "f_all": "All", "f_video": "Clips", "f_still": "Stills", "f_random": "Random", "f_copy": "Copy link",
 "reel_open": "Open video →",
 "contents_kicker": "07 / what's inside", "contents_title": "Repository contents",
 "contents_sub": "Demo media is included, and the model files are in assets/ — so you can re-render immediately.",
 "th_path": "Path", "th_desc": "Contents",
 "c1d": "55 combination records (52 renderable) with bilingual fields, AU keys, source and notes.",
 "c2d": "AU → ARKit key mapping and relative weights.",
 "c3d": "156 one-second MP4s (600×734, no baked-in labels), grouped by model and emotion.",
 "c4d": "Peak-frame WebP stills, used as posters and for still mode.",
 "c5d": "Seven emotion comparison reels plus all.mp4.",
 "c6d": "Base-key stills and contact sheets for the two avatars.",
 "c7d": "Data, render, compose and site-build scripts, including the Mixamo retargeter.",
 "c8d": "Three GLBs, textures, and the vendored three.js; provenance in NOTICE.md.",
 "c9d": "Eight Mixamo actions × two avatars at 30 fps, 3-second excerpts, 600×734; the seated clip includes a neutral stool and floor. Raw FBX files are not redistributed.",
 "c10d": "Mixamo action list, groups, native lengths and excerpt lengths.",
 "c11d": "Four FACS prototypes × three head/gaze actions on all three models, one-second MP4s and stills.",
 "c12d": "Twelve AU × movement records with per-model support and peak frames.",
 "run_kicker": "08 / run it", "run_title": "Run it",
 "run_sub": "The page needs no build. Live 3D needs a local server or Pages (browsers block module imports from file://). Re-rendering needs Blender 5.x, Python 3 and ffmpeg.",
 "run_page": "Preview the page", "run_build": "Rebuild the page", "run_render": "Re-render (example)",
 "ext_kicker": "09 / extend it", "ext_title": "Extend it",
 "x1t": "Add a model", "x1d": "Drop in a GLB with ARKit/Oculus names and register it. Both <code>mouthSmile_L</code> and <code>mouthSmileLeft</code> naming schemes are supported; keys spread over multiple meshes are applied across all of them.",
 "x2t": "Add an encoding", "x2d": "Add source / combo / noteZh / noteEn to <code>data/combos.json</code>, re-render, and the page picks it up. The three non-renderable combos (AU38/40) are kept with <code>rendered:false</code>.",
 "schema": "Data shape",
 "notes_kicker": "10 / notes", "notes_title": "A few things to know",
 "n1": "All three faces are synthetic/virtual characters; none corresponds to a real person.",
 "n2": "Intensity is fixed at 0.7 and slowed to 1 s; real micro-expressions are roughly 0.1–0.3 intensity and 0.1–0.5 s.",
 "n3": "This is an encoding visualisation, not a lie detector or diagnostic tool. Bond & DePaulo (2006) put lie-detection accuracy at 54%.",
 "n4": "Model and media licenses are documented in <code>NOTICE.md</code>; verify before commercial use.",
 "license_text": "Code: MIT. Data: CC BY 4.0. Demo media is distributed with the repo. Third-party model and Mixamo animation provenance and caveats are in <code>NOTICE.md</code>. Sources: CASME II objective classes (Wang et al., 2017); FACS/EMFACS (Ekman &amp; Friesen); MELAB simplified guide; Mixamo (Adobe).",
 "footer1": "Nonverbal Lab · v0.4 · 2026-11",
 "footer2": "Code MIT · Data CC BY 4.0 · Demo media included · Model provenance in NOTICE.md",
 "pb_play": "Pause", "pb_pause": "Play", "pb_prev": "−1 frame", "pb_next": "+1 frame", "pb_speed": "Speed", "pb_loop": "Loop", "pb_on": "on", "pb_off": "off", "pb_sync": "Sync",
 "replay_row": "Replay row", "copy_row": "Copy link", "copied": "Link copied", "peak": "peak", "one_sec": "1s", "empty": "No combinations in this filter",
}
}

TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nonverbal Lab · 非言语实验室</title>
<meta name="description" content="52 AU combinations from CASME II, FACS/EMFACS and MELAB on three faces, plus eight Mixamo actions (including a seated idle) retargeted onto two avatars. Browse, compare, slow down, reuse.">
<script type="importmap">{"imports":{"three":"./assets/vendor/three.module.js","three/addons/":"./assets/vendor/addons/"}}</script>
<style>
:root{--bg:#08090c;--panel:#101216;--line:#1e222a;--fg:#eceef3;--dim:#8a93a2;--dim2:#5f6876;--blue:#6e8bff;--blue2:#9db0ff;--amber:#e5b567}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 -apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Segoe UI",sans-serif;-webkit-font-smoothing:antialiased;padding-bottom:108px}
a{color:var(--blue2);text-decoration:none}a:hover{text-decoration:underline}
.nav{position:sticky;top:0;z-index:40;display:flex;align-items:center;justify-content:space-between;gap:18px;padding:12px 26px;background:rgba(8,9,12,.87);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.brand{display:flex;align-items:baseline;gap:10px;font-weight:650}.brand small{color:var(--dim);font-weight:400;font-size:11px}
.nav nav{display:flex;gap:15px;font-size:12px}.nav nav a{color:var(--dim)}.nav nav a:hover{color:var(--fg);text-decoration:none}
.lang{border:1px solid #2a303b;border-radius:999px;padding:4px 10px;font-size:11px;color:#cfd5df;background:none;cursor:pointer;font-family:inherit}
main{max-width:1480px;margin:0 auto;padding:0 26px}
.hero{position:relative;padding:80px 0 46px;border-bottom:1px solid var(--line)}
.eyebrow{font-family:Menlo,monospace;font-size:11px;letter-spacing:.16em;color:var(--blue2)}
h1{font-size:clamp(36px,5.6vw,70px);line-height:1.05;margin:14px 0 8px;letter-spacing:-.02em}
h1 span{display:block;font-size:.32em;font-weight:400;color:var(--dim);letter-spacing:0;margin-top:10px}
.lede{max-width:880px;color:#b7bec9;font-size:16px;line-height:1.75}
.stats{display:flex;gap:34px;flex-wrap:wrap;margin:30px 0 4px}
.stat b{display:block;font-size:28px}.stat span{font-size:11px;color:var(--dim);letter-spacing:.06em;text-transform:uppercase}
.cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.btn{display:inline-flex;align-items:center;padding:10px 17px;border-radius:999px;border:1px solid #2a303b;background:#12151b;color:var(--fg);font-size:13px}
.btn.primary{background:var(--blue);border-color:var(--blue);color:#08090c;font-weight:650}
section{padding:54px 0;border-bottom:1px solid var(--line)}
h2{font-size:25px;margin:0 0 8px}
.kicker{font-family:Menlo,monospace;font-size:11px;letter-spacing:.14em;color:var(--dim2);text-transform:uppercase;margin-bottom:9px}
.sub{color:var(--dim);max-width:820px;margin:0 0 24px;font-size:14px}
.cards4{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.cards2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card-n{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px}
.card-n h3{margin:0 0 7px;font-size:15px}.card-n p{margin:0;color:#aab2bf;font-size:13px;line-height:1.7}
.toolbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:14px}
.chip{background:#12151b;color:#c9cfda;border:1px solid #262b34;border-radius:999px;padding:6px 12px;font-size:12px;cursor:pointer;font-family:inherit}
.chip.active{background:var(--blue);border-color:var(--blue);color:#08090c;font-weight:650}
.sep{width:1px;height:20px;background:#232831;margin:0 4px}
#grid{display:flex;flex-direction:column}
.row{display:grid;grid-template-columns:200px repeat(3,minmax(0,1fr));gap:12px;padding:17px 0;border-top:1px solid #171a20;scroll-margin-top:130px}
.row2{grid-template-columns:200px repeat(2,minmax(0,1fr))}
.row:first-child{border-top:0}.row.flash{animation:flash 1.4s}
@keyframes flash{0%,100%{background:transparent}20%{background:rgba(110,139,255,.09)}}
.meta{padding-top:2px}.combo{font-family:Menlo,monospace;font-size:15px}.src{font-size:12px;margin-top:3px}.note{font-size:11px;color:#727c8b;margin-top:7px;line-height:1.5}
.mini{margin-top:9px;display:flex;gap:6px;flex-wrap:wrap}
.mini button{background:none;border:1px solid #2a303b;color:#9aa3b3;padding:3px 8px;font-size:11px;border-radius:6px;cursor:pointer}
.card{background:var(--panel);border:1px solid #1b1f26;border-radius:12px;overflow:hidden;cursor:zoom-in}
.card .h{font-size:11px;color:#8f98a8;padding:6px 9px;border-bottom:1px solid #1b1f26;display:flex;justify-content:space-between}
.card video,.card img{width:100%;display:block;background:#050608}
.card .dot{width:7px;height:7px;border-radius:50%;display:inline-block;margin-right:5px;vertical-align:1px}
.card.fac .dot{background:#a7aebb}.card.ava .dot{background:var(--amber)}.card.avs .dot{background:var(--blue)}
.card.off{background:#0b0d12;border-style:dashed;cursor:default}
.card.off .offbody{min-height:270px;display:flex;align-items:center;justify-content:center;text-align:center;padding:18px;color:#5f6875;font-size:12px;line-height:1.6}
.mbar{display:flex;align-items:center;gap:9px;flex-wrap:wrap;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:8px 11px;margin:0 0 12px}
.mbar button{background:#171b22;border:1px solid #2a303b;color:#d3d9e3;border-radius:9px;padding:6px 9px;font-size:12px;cursor:pointer;font-family:inherit}
.mbar button.primary{background:var(--blue);border-color:var(--blue);color:#08090c;font-weight:650}
.mbar input[type=range]{accent-color:var(--blue)}
.mbar label,.mbar .pb-time{font-family:Menlo,monospace;font-size:11px;color:#aeb6c4}
.empty{color:var(--dim);padding:46px 0;text-align:center}
.reelWrap{margin-bottom:18px;display:none}.reelWrap video{width:100%;border:1px solid var(--line);border-radius:14px;background:#000}
.reelLbl{color:var(--dim);font-size:12px;margin-bottom:6px;display:flex;justify-content:space-between}
.playbar{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:50;display:flex;align-items:center;gap:9px;flex-wrap:wrap;background:rgba(16,18,23,.95);border:1px solid #262c36;border-radius:16px;padding:8px 11px;backdrop-filter:blur(14px);width:min(1140px,calc(100% - 30px));box-shadow:0 12px 40px rgba(0,0,0,.45)}
.playbar button{background:#171b22;border:1px solid #2a303b;color:#d3d9e3;border-radius:9px;padding:6px 9px;font-size:12px;cursor:pointer;font-family:inherit}
.playbar button.primary{background:var(--blue);border-color:var(--blue);color:#08090c;font-weight:650}
.playbar input[type=range]{accent-color:var(--blue)}
.playbar label,.pb-time{font-family:Menlo,monospace;font-size:11px;color:#aeb6c4}.pb-time{min-width:62px;text-align:center}
.grow{flex:1;min-width:130px}.speed{display:flex;align-items:center;gap:7px}.speed input{width:105px}
.hidden{display:none!important}
table{width:100%;border-collapse:collapse;font-size:13px}th,td{text-align:left;padding:10px 12px;border-bottom:1px solid #1b1f26;vertical-align:top}
th{color:var(--dim);font-weight:500;font-size:11px;letter-spacing:.06em;text-transform:uppercase}
td code,code{color:#cfd6e4;background:#12151b;padding:2px 5px;border-radius:4px;font-size:12px}
pre{background:#0d1015;border:1px solid #1b1f26;border-radius:12px;padding:14px 16px;overflow:auto;font:12px/1.7 Menlo,monospace;color:#c8d0de}
ul.clean{margin:0;padding-left:18px;color:#aab2bf;font-size:13px;line-height:1.8}
footer{padding:32px 0 18px;color:#5e6674;font-size:11px;line-height:1.8}
dialog{border:0;background:#0c0e12;color:var(--fg);border-radius:18px;padding:0;max-width:1200px;width:94vw}dialog::backdrop{background:rgba(0,0,0,.76)}
.dlg{padding:16px}.dlg .top{display:flex;justify-content:space-between;gap:16px;margin-bottom:12px}
.dlg .grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.dlg video,.dlg img{width:100%;border-radius:10px;background:#000}
.dlg .cap{font-size:11px;color:var(--dim);text-align:center;margin-top:4px}
.close{background:none;border:0;color:#9aa3b2;font-size:24px;cursor:pointer}
.toast{position:fixed;left:50%;top:64px;transform:translateX(-50%);background:#1a1f27;border:1px solid #2c3440;color:#dfe4ec;padding:8px 14px;border-radius:10px;font-size:12px;z-index:80;opacity:0;pointer-events:none;transition:opacity .2s}.toast.show{opacity:1}
.live-grid{display:grid;grid-template-columns:minmax(0,1.1fr) 380px;gap:18px;align-items:start}
.viewer{position:relative;background:#050608;border:1px solid var(--line);border-radius:16px;overflow:hidden;height:640px}
.viewer canvas{width:100%;height:100%;display:block}
.viewer .status{position:absolute;left:12px;bottom:10px;font-size:11px;color:#9aa3b2;background:rgba(8,9,12,.75);padding:4px 9px;border-radius:6px}
.live-controls{display:flex;flex-direction:column;gap:16px;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:16px}
.live-controls h3{margin:0 0 8px;font-size:11px;color:var(--dim);font-weight:500;text-transform:uppercase;letter-spacing:.08em}
.live-controls select{width:100%;background:#12151b;color:#dfe4ec;border:1px solid #2a303b;border-radius:10px;padding:9px 10px;font:13px inherit}
.live-controls input[type=range]{width:100%;accent-color:var(--blue)}
.live-val{font-family:Menlo,monospace;font-size:12px;color:#aeb6c4;margin-top:4px}
.live-actions{display:flex;gap:8px;flex-wrap:wrap}
.live-range{display:flex;justify-content:space-between;font-size:11px;color:#aeb6c4;margin-top:7px}
.live-range b{font:400 11px Menlo,monospace;color:#dfe4ec}
.live-note{font-size:11px;color:#6f7887;line-height:1.6;margin:0}
@media(max-width:1000px){.live-grid{grid-template-columns:1fr}.viewer{height:520px}}

:root{--bg:#06070a;--panel:#0c0e13;--panel2:#11141a;--line:#1a1e26;--fg:#eef0f5;--dim:#8a93a2;--dim2:#5b6370;--blue:#7c9bff;--blue2:#b3c2ff;--amber:#e8b96d}
body{background:radial-gradient(1100px 620px at 72% -12%,rgba(124,155,255,.14),transparent 62%),var(--bg)}
section{padding:72px 0}
h2{font-size:28px}
.hero{padding:84px 0 64px}
.hero-grid{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(320px,.88fr);gap:52px;align-items:center}
.hero-copy{max-width:760px}
.hero-visual{position:relative;justify-self:end;width:min(100%,420px);border-radius:24px;overflow:hidden;border:1px solid #262b36;background:#0a0c10;box-shadow:0 30px 80px rgba(0,0,0,.55)}
.hero-visual video{width:100%;display:block;aspect-ratio:600/734;object-fit:cover}
.hero-float{position:absolute;top:14px;left:14px;display:flex;align-items:center;gap:7px;background:rgba(8,9,12,.72);border:1px solid rgba(255,255,255,.14);border-radius:999px;padding:5px 10px;font:11px Menlo,monospace;color:#cfd6e2;backdrop-filter:blur(8px)}
.hero-float i{width:7px;height:7px;border-radius:50%;background:#7c9bff;box-shadow:0 0 12px #7c9bff}
.hero-cap{position:absolute;bottom:54px;left:14px;font:11px Menlo,monospace;color:#b9c1cf;background:rgba(8,9,12,.55);padding:3px 8px;border-radius:6px}
.hero-copy h1{font-size:clamp(42px,6vw,84px)}
.hero-copy .lede{font-size:16.5px}
.stats{gap:40px;margin-top:36px}
.card-n{background:linear-gradient(180deg,#11141a,#0c0e13);transition:transform .18s,border-color .18s}
.card-n:hover{transform:translateY(-2px);border-color:#2c3340}
.btn{transition:border-color .18s,background .18s,box-shadow .18s}
.btn.primary{box-shadow:0 10px 30px rgba(124,155,255,.22)}
.btn:hover{border-color:#3d4553}
.lab-tools{position:sticky;top:57px;z-index:25;background:rgba(6,7,10,.9);backdrop-filter:blur(12px);padding:10px 0 12px;margin-bottom:8px;border-bottom:1px solid rgba(255,255,255,.05)}
.viewer{border-radius:20px;box-shadow:0 24px 70px rgba(0,0,0,.45)}
.viewer-badge{position:absolute;top:12px;left:12px;font:10px Menlo,monospace;letter-spacing:.12em;color:#aebcff;background:rgba(8,9,12,.7);border:1px solid rgba(124,155,255,.25);padding:4px 8px;border-radius:999px}
.viewer-hint{position:absolute;top:12px;right:12px;font-size:11px;color:#8a93a2;background:rgba(8,9,12,.65);padding:4px 8px;border-radius:6px}
.live-controls{box-shadow:0 18px 50px rgba(0,0,0,.28)}
#liveVal{font-size:22px;color:#e6eaf2;font-family:Menlo,monospace}
.row{padding:20px 0}
.card{transition:border-color .18s,transform .18s}.card:hover{border-color:#303846;transform:translateY(-1px)}
@media(max-width:1000px){.hero-grid{grid-template-columns:1fr;gap:34px}.hero-visual{justify-self:start;width:min(100%,380px)}}
@media(max-width:1050px){.cards4{grid-template-columns:1fr 1fr}.cards2{grid-template-columns:1fr}.row,.row2{grid-template-columns:1fr 1fr}.meta{grid-column:1/-1}.nav nav{display:none}}
@media(max-width:640px){.cards4{grid-template-columns:1fr}.row{grid-template-columns:1fr}.playbar{bottom:8px}}
</style>
</head>
<body>
<div class="nav">
  <div class="brand">Nonverbal Lab <small data-i18n="brand_sub">非言语实验室 · v0.4</small></div>
  <nav><a href="#live" data-i18n="nav_live">实时</a><a href="#lab" data-i18n="nav_atlas">图谱</a><a href="#moves" data-i18n="nav_moves">微动作</a><a href="#mixamo" data-i18n="nav_mixamo">动作库</a><a href="#combo" data-i18n="nav_combo">AU×动作</a><a href="#use" data-i18n="nav_use">用法</a><a href="#contents" data-i18n="nav_contents">内容</a><a href="#run" data-i18n="nav_run">运行</a><a href="#extend" data-i18n="nav_extend">扩展</a><a href="#license" data-i18n="nav_license">许可</a><a href="https://github.com/Tygors/nonverbal-lab" target="_blank" rel="noopener">GitHub</a></nav>
  <button class="lang" id="langBtn">EN</button>
</div>
<main>
<section class="hero">
  <div class="hero-grid">
    <div class="hero-copy">
      <div class="eyebrow" data-i18n="eyebrow">OPEN-SOURCE · 可复现</div>
      <h1>Nonverbal Lab<span data-i18n="title_sub">AU 与微表情图谱</span></h1>
      <p class="lede" data-i18n="lede">52 组 AU 组合，来自 CASME II、FACS/EMFACS 和 MELAB；渲染到三张不同的脸上。</p>
      <div class="stats">
        <div class="stat"><b>52</b><span data-i18n="stat1">AU 组合</span></div>
        <div class="stat"><b>3</b><span data-i18n="stat2">模型</span></div>
        <div class="stat"><b>156</b><span data-i18n="stat3">AU 片段</span></div>
        <div class="stat"><b>0–1</b><span data-i18n="stat4">强度 0–1</span></div>
        <div class="stat"><b>8</b><span data-i18n="stat5">Mixamo 动作</span></div>
        <div class="stat"><b>12</b><span data-i18n="stat6">AU × 动作</span></div>
      </div>
      <div class="cta"><a class="btn primary" href="#live" data-i18n="cta_live">试试实时 3D</a><a class="btn" href="#lab" data-i18n="cta_atlas">浏览图谱</a><a class="btn" href="#mixamo" data-i18n="cta_mixamo">看 Mixamo 动作</a><a class="btn" href="https://github.com/Tygors/nonverbal-lab" target="_blank" rel="noopener">GitHub</a></div>
    </div>
    <div class="hero-visual">
      <video src="media/hero/avaturn_smile.mp4" poster="media/stills/avaturn/happiness/casme2_AU6+12.webp" autoplay muted loop playsinline preload="metadata"></video>
      <div class="hero-float"><i></i> AU6+12 · 0.70</div>
      <div class="hero-cap" data-i18n="hero_cap">Avaturn · 高兴</div>
    </div>
  </div>
</section>

<section id="use">
  <div class="kicker" data-i18n="use_kicker">what you can do</div><h2 data-i18n="use_title">拿到之后能做什么</h2><p class="sub" data-i18n="use_sub">不是论文，是一套可以直接浏览、对比和继续加工的材料。</p>
  <div class="cards4">
    <div class="card-n"><h3 data-i18n="u1t">按情绪浏览</h3><p data-i18n="u1d"></p></div>
    <div class="card-n"><h3 data-i18n="u2t">三张脸同屏</h3><p data-i18n="u2d"></p></div>
    <div class="card-n"><h3 data-i18n="u3t">慢放与逐帧</h3><p data-i18n="u3d"></p></div>
    <div class="card-n"><h3 data-i18n="u4t">直接复用</h3><p data-i18n="u4d"></p></div>
  </div>
  <p class="sub" style="margin-top:16px" data-i18n="roadmap"></p>
</section>

<section id="live">
  <div class="kicker" data-i18n="live_kicker">live 3d · intensity</div><h2 data-i18n="live_title">实时调强度</h2><p class="sub" data-i18n="live_sub"></p>
  <div class="live-grid">
    <div class="viewer" id="liveViewer"><canvas id="liveCanvas"></canvas><div class="viewer-badge" data-i18n="live_badge">实时 · WEBGL</div><div class="viewer-hint" data-i18n="live_hint">拖动旋转</div><div class="status" id="liveStatus" data-i18n="live_loading">加载模型…</div></div>
    <div class="live-controls">
      <div><h3 data-i18n="live_model">模型</h3><div class="toolbar" style="margin:0">
        <button class="chip live-model active" data-model="facecap">facecap</button>
        <button class="chip live-model" data-model="avaturn">Avaturn</button>
        <button class="chip live-model" data-model="avatarsdk">AvatarSDK</button>
      </div></div>
      <div><h3 data-i18n="live_combo">组合</h3><select id="liveCombo"></select></div>
      <div><h3 data-i18n="live_intensity">强度</h3><input id="liveIntensity" type="range" min="0" max="100" step="1" value="70"><div class="live-val"><span id="liveVal">0.70</span></div></div>
      <div><h3 data-i18n="live_head">头 / 颈</h3>
        <div class="live-range"><span data-i18n="live_yaw">左右</span><b id="headYawVal">0°</b></div>
        <input id="headYaw" type="range" min="-35" max="35" step="1" value="0">
        <div class="live-range"><span data-i18n="live_pitch">上下</span><b id="headPitchVal">0°</b></div>
        <input id="headPitch" type="range" min="-25" max="25" step="1" value="0">
      </div>
      <div><h3 data-i18n="live_gaze">视线</h3>
        <div class="live-range"><span data-i18n="live_yaw">左右</span><b id="gazeYawVal">0°</b></div>
        <input id="gazeYaw" type="range" min="-22" max="22" step="1" value="0">
        <div class="live-range"><span data-i18n="live_pitch">上下</span><b id="gazePitchVal">0°</b></div>
        <input id="gazePitch" type="range" min="-18" max="18" step="1" value="0">
      </div>
      <div class="live-actions"><button class="chip" id="livePulse" data-i18n="live_pulse">Pulse 1 秒</button><button class="chip" id="liveReset" data-i18n="live_reset">归零</button><button class="chip" id="poseReset" data-i18n="live_pose_reset">姿态归零</button></div>
      <p class="live-note" data-i18n="live_note"></p>
    </div>
  </div>
</section>

<section id="lab">
  <div class="kicker" data-i18n="lab_kicker">the atlas</div><h2 data-i18n="lab_title">52 组 · 三张脸 · 可调速</h2><p class="sub" data-i18n="lab_sub"></p>
  <div class="lab-tools">
  <div class="toolbar" id="emos"></div>
  <div class="toolbar">
    <span class="src" data-i18n="f_src">来源</span>
    <button class="chip" data-src="all" data-i18n="f_all">全部</button>
    <button class="chip" data-src="casme2">CASME II</button>
    <button class="chip" data-src="melab">MELAB</button>
    <button class="chip" data-src="facs">FACS</button>
    <span class="sep"></span><span class="src" data-i18n="f_view">视图</span>
    <button class="chip" data-mode="video" data-i18n="f_video">动画</button>
    <button class="chip" data-mode="still" data-i18n="f_still">静帧</button>
    <span class="sep"></span>
    <button class="chip" id="random" data-i18n="f_random">随机一组</button>
    <button class="chip" id="copy" data-i18n="f_copy">复制当前链接</button>
  </div>
  </div>
  <div class="reelWrap" id="reelWrap"><div class="reelLbl"><span id="reelLbl"></span><a id="reelLink" href="#" target="_blank" data-i18n="reel_open">单独打开 →</a></div><video id="reel" muted loop playsinline controls preload="none"></video></div>
  <div id="grid"></div>
</section>

<section id="moves">
  <div class="kicker" data-i18n="moves_kicker">03 / micro-movements</div><h2 data-i18n="moves_title">微动作图谱</h2><p class="sub" data-i18n="moves_sub"></p>
  <div class="lab-tools">
    <div class="toolbar" id="mgroups"></div>
    <div class="toolbar" id="msources">
      <span class="src" data-i18n="m_src">来源</span>
      <span id="msrcDyn" style="display:inline-flex;gap:8px;flex-wrap:wrap"></span>
      <span class="sep"></span><span class="src" data-i18n="m_view">视图</span>
      <button class="chip" data-mmode="video" data-i18n="m_clip">动画</button>
      <button class="chip" data-mmode="still" data-i18n="m_still">静帧</button>
    </div>
  </div>
  <div class="mbar">
    <button id="mPlay" class="primary" data-i18n="pb_play">暂停</button>
    <button id="mPrev" data-i18n="pb_prev">−1 帧</button>
    <button id="mNext" data-i18n="pb_next">+1 帧</button>
    <div class="pb-time" id="mFrameLbl">00 / 24</div>
    <input id="mFrame" class="grow" type="range" min="0" max="23" step="1" value="0">
    <div class="speed"><label data-i18n="pb_speed">速度</label><input id="mSpeed" type="range" min="10" max="100" step="5" value="50"><span class="pb-time" id="mSpeedLbl">0.50×</span></div>
    <button id="mLoop" data-i18n="pb_loop">循环</button>
    <button id="mSync" data-i18n="pb_sync">同步</button>
  </div>
  <div id="mgrid"></div>
</section>

<section id="mixamo">
  <div class="kicker" data-i18n="mx_kicker">05 / mixamo gestures</div><h2 data-i18n="mx_title">Mixamo 动作库</h2><p class="sub" data-i18n="mx_sub"></p>
  <div class="toolbar" id="mxgroups"></div>
  <div class="mbar">
    <button id="mxPlay" class="primary" data-i18n="pb_play">暂停</button>
    <button id="mxReplay" data-i18n="mx_replay_all">重播全部</button>
    <div class="pb-time" id="mxTimeLbl">0.00 / 3.00s</div>
    <input id="mxTime" class="grow" type="range" min="0" max="__MXFRAMES__" step="1" value="0">
    <div class="speed"><label data-i18n="pb_speed">速度</label><input id="mxSpeed" type="range" min="25" max="100" step="5" value="100"><span class="pb-time" id="mxSpeedLbl">1.00×</span></div>
    <button id="mxLoop" data-i18n="pb_loop">循环</button>
    <button id="mxSync" data-i18n="pb_sync">同步</button>
  </div>
  <div id="mxgrid"></div>
</section>

<section id="combo">
  <div class="kicker" data-i18n="combo_kicker">06 / au × movement</div><h2 data-i18n="combo_title">AU × 微动作</h2><p class="sub" data-i18n="combo_sub"></p>
  <div class="lab-tools">
    <div class="toolbar" id="cemos"></div>
    <div class="toolbar" id="cmovebar"></div>
    <div class="toolbar">
      <span class="src" data-i18n="m_view">视图</span>
      <button class="chip" data-cmode="video" data-i18n="m_clip">动画</button>
      <button class="chip" data-cmode="still" data-i18n="m_still">静帧</button>
    </div>
  </div>
  <div class="mbar">
    <button id="cPlay" class="primary" data-i18n="pb_play">暂停</button>
    <button id="cPrev" data-i18n="pb_prev">−1 帧</button>
    <button id="cNext" data-i18n="pb_next">+1 帧</button>
    <div class="pb-time" id="cFrameLbl">00 / 24</div>
    <input id="cFrame" class="grow" type="range" min="0" max="23" step="1" value="0">
    <div class="speed"><label data-i18n="pb_speed">速度</label><input id="cSpeed" type="range" min="10" max="100" step="5" value="50"><span class="pb-time" id="cSpeedLbl">0.50×</span></div>
    <button id="cLoop" data-i18n="pb_loop">循环</button>
    <button id="cSync" data-i18n="pb_sync">同步</button>
  </div>
  <div id="cgrid"></div>
</section>

<section id="contents">
  <div class="kicker" data-i18n="contents_kicker">what's inside</div><h2 data-i18n="contents_title">仓库内容</h2><p class="sub" data-i18n="contents_sub"></p>
  <table>
    <tr><th data-i18n="th_path">路径</th><th data-i18n="th_desc">内容</th></tr>
    <tr><td><code>data/combos.json</code></td><td data-i18n="c1d"></td></tr>
    <tr><td><code>data/au_map.json</code></td><td data-i18n="c2d"></td></tr>
    <tr><td><code>media/clips/</code></td><td data-i18n="c3d"></td></tr>
    <tr><td><code>media/stills/</code></td><td data-i18n="c4d"></td></tr>
    <tr><td><code>media/compare/</code></td><td data-i18n="c5d"></td></tr>
    <tr><td><code>media/keys/ · media/sheets/</code></td><td data-i18n="c6d"></td></tr>
    <tr><td><code>scripts/</code></td><td data-i18n="c7d"></td></tr>
    <tr><td><code>assets/</code></td><td data-i18n="c8d"></td></tr>
    <tr><td><code>media/mixamo/</code></td><td data-i18n="c9d"></td></tr>
    <tr><td><code>data/mixamo.json</code></td><td data-i18n="c10d"></td></tr>
    <tr><td><code>media/combo/</code></td><td data-i18n="c11d"></td></tr>
    <tr><td><code>data/combo_moves.json</code></td><td data-i18n="c12d"></td></tr>
  </table>
</section>

<section id="run">
  <div class="kicker" data-i18n="run_kicker">run it</div><h2 data-i18n="run_title">怎么跑</h2><p class="sub" data-i18n="run_sub"></p>
  <div class="cards2">
    <div><h3 style="margin-top:0" data-i18n="run_page">预览页面</h3><pre>cd nonverbal-lab
python3 scripts/serve.py 8010
# http://localhost:8010/</pre></div>
    <div><h3 style="margin-top:0" data-i18n="run_build">重新生成页面</h3><pre>python3 scripts/build_data.py
python3 scripts/build_site.py</pre></div>
  </div>
  <div style="margin-top:16px"><h3 data-i18n="run_render">重新渲染（示例）</h3><pre>blender -b -P scripts/render_facecap.py
blender -b -P scripts/render_avatar.py -- assets/avaturn.glb avaturn
blender -b -P scripts/render_avatar.py -- assets/avatarsdk.glb avatarsdk
python3 scripts/compose.py

# Mixamo clips need your own FBX in local/experiments/mixamo/
blender -b -P scripts/render_mixamo.py -- --glb assets/avaturn.glb --tag avaturn --slug all
python3 scripts/compose_mixamo.py

# AU × head/gaze (one pair; loop over combo_pairs_data.py for the set)
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
python3 scripts/compose_combo.py
python3 scripts/build_combo_data.py</pre></div>
</section>

<section id="extend">
  <div class="kicker" data-i18n="ext_kicker">extend it</div><h2 data-i18n="ext_title">怎么加东西</h2>
  <div class="cards2">
    <div class="card-n"><h3 data-i18n="x1t">加一个模型</h3><p data-i18n="x1d"></p></div>
    <div class="card-n"><h3 data-i18n="x2t">加一套编码</h3><p data-i18n="x2d"></p></div>
  </div>
  <h3 style="margin-top:24px" data-i18n="schema">数据形状</h3>
  <pre>{
  "emotion": "sadness",
  "source": "casme2",
  "combo": "AU15",
  "slug": "casme2_AU15",
  "auKeys": { "mouthFrown_L": 1.0, "mouthFrown_R": 1.0 },
  "noteZh": "CASME II V 类 · 该组 20 例",
  "noteEn": "CASME II class V · 20 samples in this class",
  "rendered": true
}</pre>
</section>

<section id="license">
  <div class="kicker" data-i18n="notes_kicker">notes</div><h2 data-i18n="notes_title">使用前知道这几件事</h2>
  <div class="cards2">
    <div><ul class="clean"><li data-i18n="n1"></li><li data-i18n="n2"></li><li data-i18n="n3"></li><li data-i18n="n4"></li></ul></div>
    <div class="card-n"><h3 data-i18n="license_title">许可</h3><p data-i18n="license_text"></p></div>
  </div>
</section>

<footer><div data-i18n="footer1">Nonverbal Lab · v0.4 · 2026-11</div><div data-i18n="footer2"></div><div><a href="https://github.com/Tygors/nonverbal-lab">GitHub</a> · <a href="https://tygors.github.io/nonverbal-lab/">GitHub Pages</a></div></footer>
</main>

<div class="playbar" id="playbar">
  <button id="pbPlay" class="primary" data-i18n="pb_play">暂停</button>
  <button id="prevFrame" data-i18n="pb_prev">−1 帧</button>
  <button id="nextFrame" data-i18n="pb_next">+1 帧</button>
  <div class="pb-time" id="frameLbl">00 / 24</div>
  <input id="frameRange" class="grow" type="range" min="0" max="23" step="1" value="0">
  <div class="speed"><label data-i18n="pb_speed">速度</label><input id="speedRange" type="range" min="10" max="100" step="5" value="50"><span class="pb-time" id="speedLbl">0.50×</span></div>
  <button id="loopBtn">循环</button>
  <button id="syncBtn" data-i18n="pb_sync">同步</button>
</div>

<dialog id="dlg"><div class="dlg">
  <div class="top"><div><div class="combo" id="dTitle"></div><div class="note" id="dNote"></div></div><button class="close" id="dClose">×</button></div>
  <div class="grid3" id="dGrid"></div>
</div></dialog>
<div class="toast" id="toast"></div>

<script>
const STR=__STR__;
const DATA=__DATA__, EMOS=__EMOS__, MODELS=__MODELS__;
const MOVES=__MOVES__, MGROUPS=__MGROUPS__, MSOURCES=__MSOPS__, MMODELS=__MMODELS__;
const XMOVES=__XMOVES__, MXGROUPS=__XGROUPS__, MXMODELS=__XMODELS__;
const CITEMS=__CITEMS__, CEMOS=__CEMOS__, CMOVEDEFS=__CMOVEDEFS__, CMODELS=__CMODELS__;
const SRC_COLOR={casme2:'#6e8bff',melab:'#e5b567',facs:'#82c8a0'};
const MSRC_COLOR={ma52:'#82c8a0',mumin:'#e5b567',mcneill:'#6e8bff'};
let LANG='zh';
try{LANG=localStorage.getItem('atlas-lang-v2')||'en';}catch(e){}
{const q=new URLSearchParams(location.search);if(q.get('lang')==='zh'||q.get('lang')==='en')LANG=q.get('lang');}
window.ATLAS_DATA=DATA; window.ATLAS_EMOS=EMOS; window.ATLAS_MODELS=MODELS; window.ATLAS_STR=STR; window.ATLAS_LANG=LANG;
const state={emo:'happiness',src:'all',mode:'video',speed:0.5,playing:true,loop:true,frame:0};
const grid=document.getElementById('grid'),dlg=document.getElementById('dlg');
const frameRange=document.getElementById('frameRange'),frameLbl=document.getElementById('frameLbl');
const speedRange=document.getElementById('speedRange'),speedLbl=document.getElementById('speedLbl');
let visible=[], labVisible=false;
const t=k=>(STR[LANG]&&STR[LANG][k])||k;
const tx=(d,k)=>d[k+(LANG==='zh'?'Zh':'En')]||d[k+'Zh']||d[k];
const el=(tag,cls,x)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(x!=null)e.textContent=x;return e;};
const filtered=()=>DATA.filter(d=>d.rendered&&(state.emo==='all'||d.emotion===state.emo)&&(state.src==='all'||d.source===state.src));
const fmt=f=>String(f).padStart(2,'0')+' / 24';

function applyLang(){
 window.ATLAS_LANG=LANG; window.dispatchEvent(new CustomEvent('atlas-lang',{detail:{lang:LANG}}));
 document.documentElement.lang=LANG==='zh'?'zh-CN':'en';
 document.title=LANG==='zh'?'Nonverbal Lab · 非言语实验室':'Nonverbal Lab';
 document.querySelectorAll('[data-i18n]').forEach(e=>{e.innerHTML=t(e.dataset.i18n);});
 document.getElementById('langBtn').textContent=LANG==='zh'?'EN':'中文';
 try{localStorage.setItem('atlas-lang-v2',LANG);}catch(e){}
 buildChips(); fillLiveCombos(); render(); buildMoveChips(); renderMoves(); updateMBar();
 buildMxGroups(); renderMixamo(); updateMxBar();
 buildComboChips(); renderCombos(); updateComboBar();
}
function bind(v,src,poster){v.muted=true;v.loop=state.loop;v.playsInline=true;v.preload='none';if(poster)v.poster=poster;v.dataset.src=src;
 v.addEventListener('loadeddata',()=>{v.playbackRate=state.speed;try{v.currentTime=state.frame/24;}catch(e){}if(state.playing)v.play().catch(()=>{});});}
function hydrate(v){if(v.dataset.src&&!v.src){v.src=v.dataset.src;v.load();}}
function render(){
 grid.innerHTML='';visible=[];const list=filtered();
 if(!list.length){grid.appendChild(el('div','empty',t('empty')));return;}
 const rw=document.getElementById('reelWrap');
 if(state.emo!=='all'){rw.style.display='block';const z=EMOS.find(e=>e.key===state.emo)||{};document.getElementById('reelLbl').textContent=(LANG==='zh'?z.zh:z.en)+' · '+(LANG==='zh'?'整组三列对比':'full-group comparison');
  const link=document.getElementById('reelLink');link.href='media/compare/'+state.emo+'.mp4';const r=document.getElementById('reel');if(r.dataset.src!==link.href){r.dataset.src=link.href;r.src=link.href;r.load();}r.playbackRate=state.speed;}
 else rw.style.display='none';
 for(const d of list){
  const row=el('div','row');row.id='row-'+d.slug;
  const meta=el('div','meta');meta.appendChild(el('div','combo',d.combo));
  const s=el('div','src',tx(d,'source'));s.style.color=SRC_COLOR[d.source]||'#8a93a2';meta.appendChild(s);
  meta.appendChild(el('div','note',tx(d,'note')));
  const mini=el('div','mini');
  const rp=el('button','',t('replay_row'));rp.onclick=()=>{restart(0);row.querySelectorAll('video').forEach(v=>{hydrate(v);v.currentTime=0;v.play().catch(()=>{});});};
  const cp=el('button','',t('copy_row'));cp.onclick=()=>copyLink(d.slug);
  mini.appendChild(rp);mini.appendChild(cp);meta.appendChild(mini);row.appendChild(meta);
  for(const m of MODELS){
   const card=el('div','card '+m.key.slice(0,3));const h=el('div','h');
   const left=el('span');left.appendChild(el('span','dot'));left.appendChild(document.createTextNode(m.name));
   h.appendChild(left);h.appendChild(el('span','',state.mode==='video'?t('one_sec'):t('peak')));card.appendChild(h);
   if(state.mode==='video'){const v=document.createElement('video');bind(v,'media/clips/'+m.key+'/'+d.emotion+'/'+d.slug+'.mp4','media/stills/'+m.key+'/'+d.emotion+'/'+d.slug+'.webp');card.appendChild(v);visible.push(v);}
   else{const im=el('img');im.loading='lazy';im.src='media/stills/'+m.key+'/'+d.emotion+'/'+d.slug+'.webp';im.alt=m.name;card.appendChild(im);}
   card.onclick=()=>openModal(d);row.appendChild(card);
  }
  grid.appendChild(row);
 }
 const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){e.target.querySelectorAll('video[data-src]').forEach(hydrate);io.unobserve(e.target);}}},{rootMargin:'800px'});
 grid.querySelectorAll('.row').forEach(r=>io.observe(r));
 updateBars();
}
function updateBars(){document.getElementById('playbar').classList.toggle('hidden',state.mode!=='video'||!labVisible);frameLbl.textContent=fmt(state.frame);frameRange.value=state.frame;speedLbl.textContent=state.speed.toFixed(2)+'×';document.getElementById('pbPlay').textContent=state.playing?t('pb_play'):t('pb_pause');document.getElementById('loopBtn').textContent=t('pb_loop')+'：'+(state.loop?t('pb_on'):t('pb_off'));}
function setAllFrame(f,pause=true){state.frame=Math.max(0,Math.min(23,f));if(pause)setPlaying(false);for(const v of visible){hydrate(v);try{v.currentTime=state.frame/24;}catch(e){}}updateBars();}
function setPlaying(on){state.playing=on;for(const v of visible){if(on)v.play().catch(()=>{});else v.pause();}updateBars();}
function restart(f){state.frame=f||0;for(const v of visible){try{v.currentTime=(f||0)/24;}catch(e){}}updateBars();}
function applySpeed(){for(const v of visible)v.playbackRate=state.speed;const r=document.getElementById('reel');if(r)r.playbackRate=state.speed;updateBars();}
function openModal(d){document.getElementById('dTitle').textContent=(LANG==='zh'?d.emotionZh:d.emotionEn)+' · '+d.combo+' · '+tx(d,'source');document.getElementById('dNote').textContent=tx(d,'note');
 const g=document.getElementById('dGrid');g.innerHTML='';
 for(const m of MODELS){const w=el('div');
  if(state.mode==='video'){const v=document.createElement('video');v.src='media/clips/'+m.key+'/'+d.emotion+'/'+d.slug+'.mp4';v.poster='media/stills/'+m.key+'/'+d.emotion+'/'+d.slug+'.webp';v.muted=true;v.loop=true;v.playsInline=true;v.autoplay=true;v.controls=true;v.playbackRate=state.speed;w.appendChild(v);}
  else{const im=el('img');im.src='media/stills/'+m.key+'/'+d.emotion+'/'+d.slug+'.webp';w.appendChild(im);}
  w.appendChild(el('div','cap',m.name+' · '+(LANG==='zh'?m.capZh:m.capEn)));g.appendChild(w);}
 dlg.showModal();}
document.getElementById('dClose').onclick=()=>dlg.close();dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});
const emoBar=document.getElementById('emos');
function buildChips(){
 emoBar.innerHTML='';
 const all=el('button','chip',(LANG==='zh'?'全部 ':'All ')+DATA.filter(d=>d.rendered).length);all.dataset.emo='all';
 all.onclick=()=>{state.emo='all';syncChips('emo','all');render();setHash();};emoBar.appendChild(all);
 for(const e of EMOS){const b=el('button','chip',(LANG==='zh'?e.zh:e.en)+' '+e.n);b.dataset.emo=e.key;b.onclick=()=>{state.emo=e.key;syncChips('emo',e.key);render();setHash();};emoBar.appendChild(b);}
 syncChips('emo',state.emo);syncChips('src',state.src);syncChips('mode',state.mode);
}
function fillLiveCombos(){
 const sel=document.getElementById('liveCombo'); if(!sel) return;
 const keep=sel.value; sel.innerHTML='';
 for(const e of EMOS){const items=DATA.filter(d=>d.rendered&&d.emotion===e.key); if(!items.length)continue;
  const og=document.createElement('optgroup'); og.label=(LANG==='zh'?e.zh:e.en);
  for(const d of items){const o=document.createElement('option');o.value=d.slug;o.textContent=d.combo+' · '+(LANG==='zh'?d.sourceZh:d.sourceEn);og.appendChild(o);}
  sel.appendChild(og);}
 if(keep) sel.value=keep;
 if(!sel.value && DATA.some(d=>d.rendered)) sel.value=DATA.find(d=>d.rendered).slug;
}
function syncChips(k,v){document.querySelectorAll('[data-'+k+']').forEach(x=>x.classList.toggle('active',x.dataset[k]===v));}
document.querySelectorAll('[data-src]').forEach(b=>b.onclick=()=>{state.src=b.dataset.src;syncChips('src',state.src);render();setHash();});
document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>{state.mode=b.dataset.mode;syncChips('mode',state.mode);render();setHash();});
document.getElementById('random').onclick=()=>{const l=DATA.filter(d=>d.rendered);const d=l[Math.floor(Math.random()*l.length)];state.emo=d.emotion;state.src='all';buildChips();render();setHash();setTimeout(()=>{const row=document.getElementById('row-'+d.slug);if(row){row.scrollIntoView({behavior:'smooth',block:'center'});row.classList.add('flash');setTimeout(()=>row.classList.remove('flash'),1500);}},90);};
document.getElementById('copy').onclick=()=>copyLink();
document.getElementById('langBtn').onclick=()=>{LANG=LANG==='zh'?'en':'zh';applyLang();};
document.getElementById('pbPlay').onclick=()=>setPlaying(!state.playing);
document.getElementById('prevFrame').onclick=()=>setAllFrame(state.frame-1);
document.getElementById('nextFrame').onclick=()=>setAllFrame(state.frame+1);
frameRange.oninput=()=>setAllFrame(parseInt(frameRange.value,10));
speedRange.oninput=()=>{state.speed=parseInt(speedRange.value,10)/100;applySpeed();};
document.getElementById('loopBtn').onclick=()=>{state.loop=!state.loop;for(const v of visible)v.loop=state.loop;updateBars();};
document.getElementById('syncBtn').onclick=()=>{setAllFrame(0,false);if(state.playing)setPlaying(true);};
function setHash(combo){const p=new URLSearchParams();p.set('emo',state.emo);p.set('src',state.src);p.set('mode',state.mode);if(combo)p.set('combo',combo);history.replaceState(null,'','#'+p.toString());}
function copyLink(combo){setHash(combo);const url=location.href;(navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(()=>toast(t('copied'))).catch(()=>toast(url));}
function toast(x){const n=document.getElementById('toast');n.textContent=x;n.classList.add('show');clearTimeout(n._t);n._t=setTimeout(()=>n.classList.remove('show'),1800);}
function init(){const p=new URLSearchParams(location.hash.slice(1));if(p.get('emo'))state.emo=p.get('emo');if(p.get('src'))state.src=p.get('src');if(p.get('mode')==='still')state.mode='still';if(p.get('mgroup'))mstate.group=p.get('mgroup');if(p.get('msrc'))mstate.src=p.get('msrc');if(p.get('mmode')==='still')mstate.mode='still';if(p.get('mxgroup'))mxstate.group=p.get('mxgroup');if(p.get('cemo'))cstate.emo=p.get('cemo');if(p.get('cmove'))cstate.move=p.get('cmove');if(p.get('cmode')==='still')cstate.mode='still';const combo=p.get('combo'),move=p.get('move'),mx=p.get('mx'),cau=p.get('cau');speedRange.value=Math.round(state.speed*100);document.getElementById('mSpeed').value=Math.round(mstate.speed*100);document.getElementById('mxSpeed').value=Math.round(mxstate.speed*100);document.getElementById('cSpeed').value=Math.round(cstate.speed*100);applyLang();if(combo){setTimeout(()=>{const row=document.getElementById('row-'+combo);if(row){row.scrollIntoView({behavior:'smooth',block:'center'});row.classList.add('flash');setTimeout(()=>row.classList.remove('flash'),1500);}},120);}if(move){setTimeout(()=>{const row=document.getElementById('mrow-'+move);if(row){row.scrollIntoView({behavior:'smooth',block:'center'});row.classList.add('flash');setTimeout(()=>row.classList.remove('flash'),1500);}},140);}if(mx){setTimeout(()=>{const row=document.getElementById('mxrow-'+mx);if(row){row.scrollIntoView({behavior:'smooth',block:'center'});row.classList.add('flash');setTimeout(()=>row.classList.remove('flash'),1500);}},160);}if(cau){setTimeout(()=>{const row=document.getElementById('crow-'+cau);if(row){row.scrollIntoView({behavior:'smooth',block:'center'});row.classList.add('flash');setTimeout(()=>row.classList.remove('flash'),1500);}},180);}requestAnimationFrame(tick);requestAnimationFrame(mTick);requestAnimationFrame(mxTick);requestAnimationFrame(cTick);}
function tick(){const v=visible.find(x=>!x.paused&&x.readyState>=2);if(v){const f=Math.min(23,Math.floor(v.currentTime*24));if(f!==state.frame){state.frame=f;frameRange.value=f;frameLbl.textContent=fmt(f);}}requestAnimationFrame(tick);}
window.addEventListener('keydown',e=>{if(dlg.open)return;if(e.code==='Space'){e.preventDefault();setPlaying(!state.playing);}if(e.code==='ArrowLeft'){e.preventDefault();setAllFrame(state.frame-1);}if(e.code==='ArrowRight'){e.preventDefault();setAllFrame(state.frame+1);}if(e.key==='r'||e.key==='R'){setAllFrame(0,false);if(state.playing)setPlaying(true);}});
{const q=new URLSearchParams(location.search);if(q.get('only')==='live'){document.querySelectorAll('section:not(#live)').forEach(e=>e.style.display='none');const h=document.querySelector('.hero');if(h)h.style.display='none';document.body.style.paddingBottom='0';}
if(q.get('only')==='lab'){document.querySelectorAll('section:not(#lab)').forEach(e=>e.style.display='none');const h=document.querySelector('.hero');if(h)h.style.display='none';document.body.style.paddingBottom='0';}
if(q.get('only')==='moves'){document.querySelectorAll('section:not(#moves)').forEach(e=>e.style.display='none');const h=document.querySelector('.hero');if(h)h.style.display='none';document.body.style.paddingBottom='0';}
if(q.get('only')==='mixamo'){document.querySelectorAll('section:not(#mixamo)').forEach(e=>e.style.display='none');const h=document.querySelector('.hero');if(h)h.style.display='none';document.body.style.paddingBottom='0';}
if(q.get('only')==='combo'){document.querySelectorAll('section:not(#combo)').forEach(e=>e.style.display='none');const h=document.querySelector('.hero');if(h)h.style.display='none';document.body.style.paddingBottom='0';}}
window.addEventListener('error',e=>{const st=document.getElementById('liveStatus');if(st)st.textContent='JS error: '+(e.message||'unknown');});
window.addEventListener('unhandledrejection',e=>{const st=document.getElementById('liveStatus');if(st)st.textContent='Load error: '+((e.reason&&e.reason.message)||e.reason||'');});
setTimeout(()=>{const st=document.getElementById('liveStatus');if(st&&(st.textContent.indexOf('加载模型')===0||st.textContent.indexOf('Loading')===0)){st.textContent=(document.documentElement.lang==='zh-CN')?'加载超时：检查网络或 WebGL':'Load timeout: check network or WebGL';}},9000);
{const lab=document.getElementById('lab'); if(lab) new IntersectionObserver(es=>{labVisible=es[0].isIntersecting;updateBars();},{threshold:0.03}).observe(lab);}
/* ---------- micro-movement atlas ---------- */
const mstate={group:'all',src:'all',mode:'video',speed:0.5,playing:true,loop:true,frame:0};
const mgrid=document.getElementById('mgrid');
let moveVisible=[];
window.ATLAS_MOVES=MOVES;
const mtx=(d,k)=>d[k+(LANG==='zh'?'Zh':'En')]||d[k+'Zh']||d[k];
const mfmt=f=>String(f).padStart(2,'0')+' / 24';
const mSourceColor=k=>MSRC_COLOR[k]||'#8a93a2';
const mSourceLabel=k=>{const s=MSOURCES.find(x=>x.key===k)||{};return LANG==='zh'?(s.zh||k):(s.en||k);};
function mFiltered(){return MOVES.filter(d=>d.show!==false&&(mstate.group==='all'||d.group===mstate.group)&&(mstate.src==='all'||d.source===mstate.src));}
function mBind(v,src,poster){v.muted=true;v.loop=mstate.loop;v.playsInline=true;v.preload='none';if(poster)v.poster=poster;v.dataset.src=src;
 v.addEventListener('loadeddata',()=>{v.playbackRate=mstate.speed;try{v.currentTime=mstate.frame/24;}catch(e){}if(mstate.playing)v.play().catch(()=>{});});}
function mHydrate(v){if(v.dataset.src&&!v.src){v.src=v.dataset.src;v.load();}}
function renderMoves(){
 mgrid.innerHTML='';moveVisible=[];
 const list=mFiltered();
 if(!list.length){mgrid.appendChild(el('div','empty',t('empty')));updateMBar();return;}
 for(const d of list){
  const row=el('div','row');row.id='mrow-'+d.slug;
  const meta=el('div','meta');meta.appendChild(el('div','combo',mtx(d,'label')));
  const s=el('div','src',mSourceLabel(d.source));s.style.color=mSourceColor(d.source);meta.appendChild(s);
  meta.appendChild(el('div','note',mtx(d,'definition')));
  const mini=el('div','mini');
  const rp=el('button','',t('m_replay'));rp.onclick=()=>{mSetAllFrame(0,false);if(mstate.playing)mSetPlaying(true);row.querySelectorAll('video').forEach(v=>{mHydrate(v);try{v.currentTime=0;}catch(e){}v.play().catch(()=>{});});};
  const cp=el('button','',t('m_copy'));cp.onclick=()=>mCopyLink(d.slug);
  mini.appendChild(rp);mini.appendChild(cp);meta.appendChild(mini);row.appendChild(meta);
  for(const m of MMODELS){
   const cls=m.key==='facecap'?'fac':m.key==='avaturn'?'ava':'avs';
   const ok=!!d.support[m.key]&&(!d.rendered||d.rendered[m.key]!==false);
   const card=el('div','card '+cls+(ok?'':' off'));
   const h=el('div','h');const left=el('span');left.appendChild(el('span','dot'));left.appendChild(document.createTextNode(m.key));
   h.appendChild(left);h.appendChild(el('span','',mstate.mode==='video'?t('m_one_sec'):t('m_peak')));card.appendChild(h);
   if(!ok){card.appendChild(el('div','offbody',d.support[m.key]?t('m_missing'):t('m_no_body')));}
   else if(mstate.mode==='video'){
    const v=document.createElement('video');mBind(v,'media/move/clips/'+m.key+'/'+d.group+'/'+d.slug+'.mp4','media/move/stills/'+m.key+'/'+d.group+'/'+d.slug+'.webp');card.appendChild(v);moveVisible.push(v);
    card.onclick=()=>{if(v.paused)v.play().catch(()=>{});else v.pause();};
   } else {
    const im=el('img');im.loading='lazy';im.src='media/move/stills/'+m.key+'/'+d.group+'/'+d.slug+'.webp';im.alt=m.key;card.appendChild(im);
   }
   row.appendChild(card);
  }
  mgrid.appendChild(row);
 }
 const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){e.target.querySelectorAll('video[data-src]').forEach(mHydrate);io.unobserve(e.target);}}},{rootMargin:'800px'});
 mgrid.querySelectorAll('.row').forEach(r=>io.observe(r));
 updateMBar();
}
function updateMBar(){
 const lbl=document.getElementById('mFrameLbl');if(!lbl)return;
 lbl.textContent=mfmt(mstate.frame);document.getElementById('mFrame').value=mstate.frame;
 document.getElementById('mSpeedLbl').textContent=mstate.speed.toFixed(2)+'×';
 document.getElementById('mPlay').textContent=mstate.playing?t('pb_play'):t('pb_pause');
 document.getElementById('mLoop').textContent=t('pb_loop')+'：'+(mstate.loop?t('pb_on'):t('pb_off'));
}
function mSetAllFrame(f,pause=true){mstate.frame=Math.max(0,Math.min(23,f));if(pause)mSetPlaying(false);for(const v of moveVisible){mHydrate(v);try{v.currentTime=mstate.frame/24;}catch(e){}}updateMBar();}
function mSetPlaying(on){mstate.playing=on;for(const v of moveVisible){if(on)v.play().catch(()=>{});else v.pause();}updateMBar();}
function mApplySpeed(){for(const v of moveVisible)v.playbackRate=mstate.speed;updateMBar();}
function mSyncChips(k,v){document.querySelectorAll('[data-'+k+']').forEach(x=>x.classList.toggle('active',x.dataset[k]===v));}
function buildMoveChips(){
 const bar=document.getElementById('mgroups');bar.innerHTML='';
 const shown=MOVES.filter(d=>d.show!==false);
 const all=el('button','chip',(LANG==='zh'?'全部 ':'All ')+shown.length);all.dataset.mgroup='all';
 all.onclick=()=>{mstate.group='all';mSyncChips('mgroup','all');renderMoves();mSetHash();};bar.appendChild(all);
 for(const g of MGROUPS){const n=shown.filter(d=>d.group===g.key).length;if(!n)continue;const b=el('button','chip',(LANG==='zh'?g.zh:g.en)+' '+n);b.dataset.mgroup=g.key;
  b.onclick=()=>{mstate.group=g.key;mSyncChips('mgroup',g.key);renderMoves();mSetHash();};bar.appendChild(b);}
 const holder=document.getElementById('msrcDyn');holder.innerHTML='';
 const sa=el('button','chip',(LANG==='zh'?'全部':'All'));sa.dataset.msrc='all';
 sa.onclick=()=>{mstate.src='all';mSyncChips('msrc','all');renderMoves();mSetHash();};holder.appendChild(sa);
 for(const s of MSOURCES){const b=el('button','chip',LANG==='zh'?s.zh:s.en);b.dataset.msrc=s.key;
  b.onclick=()=>{mstate.src=s.key;mSyncChips('msrc',s.key);renderMoves();mSetHash();};holder.appendChild(b);}
 mSyncChips('mgroup',mstate.group);mSyncChips('msrc',mstate.src);mSyncChips('mmode',mstate.mode);
}
document.querySelectorAll('[data-mmode]').forEach(b=>b.onclick=()=>{mstate.mode=b.dataset.mmode;mSyncChips('mmode',mstate.mode);renderMoves();mSetHash();});
document.getElementById('mPlay').onclick=()=>mSetPlaying(!mstate.playing);
document.getElementById('mPrev').onclick=()=>mSetAllFrame(mstate.frame-1);
document.getElementById('mNext').onclick=()=>mSetAllFrame(mstate.frame+1);
document.getElementById('mFrame').oninput=()=>mSetAllFrame(parseInt(document.getElementById('mFrame').value,10));
document.getElementById('mSpeed').oninput=()=>{mstate.speed=parseInt(document.getElementById('mSpeed').value,10)/100;mApplySpeed();};
document.getElementById('mLoop').onclick=()=>{mstate.loop=!mstate.loop;for(const v of moveVisible)v.loop=mstate.loop;updateMBar();};
document.getElementById('mSync').onclick=()=>{mSetAllFrame(0,false);if(mstate.playing)mSetPlaying(true);};
function mSetHash(slug){const p=new URLSearchParams();p.set('mgroup',mstate.group);p.set('msrc',mstate.src);p.set('mmode',mstate.mode);if(slug)p.set('move',slug);history.replaceState(null,'','#'+p.toString());}
function mCopyLink(slug){mSetHash(slug);const url=location.href;(navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(()=>toast(t('copied'))).catch(()=>toast(url));}
function mTick(){const v=moveVisible.find(x=>!x.paused&&x.readyState>=2);if(v){const f=Math.min(23,Math.floor(v.currentTime*24));if(f!==mstate.frame){mstate.frame=f;document.getElementById('mFrame').value=f;document.getElementById('mFrameLbl').textContent=mfmt(f);}}requestAnimationFrame(mTick);}
/* ---------- mixamo gesture library ---------- */
const mxstate={group:'all',speed:1,playing:true,loop:false,frame:0};
const mxgrid=document.getElementById('mxgrid');
const MXFPS=(XMOVES[0]&&XMOVES[0].fps)||30, MXFRAMES=(XMOVES[0]&&XMOVES[0].frames)||90, MXSEC=MXFRAMES/MXFPS;
let mxVisible=[];
window.ATLAS_MIXAMO=XMOVES;
function mxFiltered(){return XMOVES.filter(d=>d.show!==false&&(mxstate.group==='all'||d.group===mxstate.group));}
function mxBind(v,src,poster){v.muted=true;v.loop=mxstate.loop;v.playsInline=true;v.preload='none';if(poster)v.poster=poster;v.dataset.src=src;
 v.addEventListener('loadeddata',()=>{v.playbackRate=mxstate.speed;try{v.currentTime=mxstate.frame/MXFPS;}catch(e){}if(mxstate.playing)v.play().catch(()=>{});});}
function mxHydrate(v){if(v.dataset.src&&!v.src){v.src=v.dataset.src;v.load();}}
function mxNativeText(d){return 'Mixamo · '+t('mx_excerpt')+' ('+t('mx_native')+' '+Number(d.nativeDuration).toFixed(1)+t('mx_sec')+')';}
function renderMixamo(){
 mxgrid.innerHTML='';mxVisible=[];
 const list=mxFiltered();
 if(!list.length){mxgrid.appendChild(el('div','empty',t('empty')));updateMxBar();return;}
 for(const d of list){
  const row=el('div','row row2');row.id='mxrow-'+d.slug;
  const meta=el('div','meta');meta.appendChild(el('div','combo',mtx(d,'label')));
  const s=el('div','src','Mixamo');s.style.color='#e8b96d';meta.appendChild(s);
  meta.appendChild(el('div','note',mtx(d,'definition')));
  meta.appendChild(el('div','note',mxNativeText(d)));
  const mini=el('div','mini');
  const rp=el('button','',t('m_replay'));rp.onclick=()=>{row.querySelectorAll('video').forEach(v=>{mxHydrate(v);try{v.currentTime=0;}catch(e){}v.play().catch(()=>{});});};
  const cp=el('button','',t('m_copy'));cp.onclick=()=>mxCopyLink(d.slug);
  mini.appendChild(rp);mini.appendChild(cp);meta.appendChild(mini);row.appendChild(meta);
  for(const m of MXMODELS){
   const cls=m.key==='avaturn'?'ava':'avs';
   const ok=d.rendered&&d.rendered[m.key]!==false;
   const card=el('div','card '+cls+(ok?'':' off'));
   const h=el('div','h');const left=el('span');left.appendChild(el('span','dot'));left.appendChild(document.createTextNode(m.name));
   h.appendChild(left);h.appendChild(el('span','',t('mx_fps')));card.appendChild(h);
   if(!ok){card.appendChild(el('div','offbody',t('mx_missing')));}
   else{
    const v=document.createElement('video');
    mxBind(v,'media/mixamo/clips/'+m.key+'/'+d.slug+'.mp4','media/mixamo/stills/'+m.key+'/'+d.slug+'.webp');
    card.appendChild(v);mxVisible.push(v);
    card.onclick=()=>{if(v.paused){if(v.ended){try{v.currentTime=0;}catch(e){}}v.play().catch(()=>{});}else v.pause();};
   }
   row.appendChild(card);
  }
  mxgrid.appendChild(row);
 }
 const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){e.target.querySelectorAll('video[data-src]').forEach(mxHydrate);io.unobserve(e.target);}}},{rootMargin:'800px'});
 mxgrid.querySelectorAll('.row').forEach(r=>io.observe(r));
 updateMxBar();
}
function mxFmt(f){return (f/MXFPS).toFixed(2)+' / '+MXSEC.toFixed(2)+'s';}
function updateMxBar(){
 const lbl=document.getElementById('mxTimeLbl');if(!lbl)return;
 lbl.textContent=mxFmt(mxstate.frame);document.getElementById('mxTime').value=mxstate.frame;
 document.getElementById('mxSpeedLbl').textContent=mxstate.speed.toFixed(2)+'×';
 document.getElementById('mxPlay').textContent=mxstate.playing?t('pb_play'):t('pb_pause');
 document.getElementById('mxLoop').textContent=t('pb_loop')+'：'+(mxstate.loop?t('pb_on'):t('pb_off'));
}
function mxSetAllFrame(f,pause=true){mxstate.frame=Math.max(0,Math.min(MXFRAMES-1,f));if(pause)mxSetPlaying(false);for(const v of mxVisible){mxHydrate(v);try{v.currentTime=mxstate.frame/MXFPS;}catch(e){}}updateMxBar();}
function mxSetPlaying(on){mxstate.playing=on;for(const v of mxVisible){if(on){if(v.ended){try{v.currentTime=0;}catch(e){}}v.play().catch(()=>{});}else v.pause();}updateMxBar();}
function mxApplySpeed(){for(const v of mxVisible)v.playbackRate=mxstate.speed;updateMxBar();}
function mxSyncChips(k,v){document.querySelectorAll('[data-'+k+']').forEach(x=>x.classList.toggle('active',x.dataset[k]===v));}
function buildMxGroups(){
 const bar=document.getElementById('mxgroups');if(!bar)return;bar.innerHTML='';
 const shown=XMOVES.filter(d=>d.show!==false);
 const all=el('button','chip',(LANG==='zh'?'全部 ':'All ')+shown.length);all.dataset.mxgroup='all';
 all.onclick=()=>{mxstate.group='all';mxSyncChips('mxgroup','all');renderMixamo();mxSetHash();};bar.appendChild(all);
 for(const g of MXGROUPS){const n=shown.filter(d=>d.group===g.key).length;if(!n)continue;const b=el('button','chip',(LANG==='zh'?g.zh:g.en)+' '+n);b.dataset.mxgroup=g.key;
  b.onclick=()=>{mxstate.group=g.key;mxSyncChips('mxgroup',g.key);renderMixamo();mxSetHash();};bar.appendChild(b);}
 mxSyncChips('mxgroup',mxstate.group);
}
document.getElementById('mxPlay').onclick=()=>mxSetPlaying(!mxstate.playing);
document.getElementById('mxReplay').onclick=()=>{mxSetAllFrame(0,false);mxSetPlaying(true);};
document.getElementById('mxTime').oninput=()=>mxSetAllFrame(parseInt(document.getElementById('mxTime').value,10));
document.getElementById('mxSpeed').oninput=()=>{mxstate.speed=parseInt(document.getElementById('mxSpeed').value,10)/100;mxApplySpeed();};
document.getElementById('mxLoop').onclick=()=>{mxstate.loop=!mxstate.loop;for(const v of mxVisible)v.loop=mxstate.loop;updateMxBar();};
document.getElementById('mxSync').onclick=()=>{mxSetAllFrame(0,false);mxSetPlaying(true);};
function mxSetHash(slug){const p=new URLSearchParams();p.set('mxgroup',mxstate.group);if(slug)p.set('mx',slug);history.replaceState(null,'','#'+p.toString());}
function mxCopyLink(slug){mxSetHash(slug);const url=location.href;(navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(()=>toast(t('copied'))).catch(()=>toast(url));}
function mxTick(){const v=mxVisible.find(x=>!x.paused&&x.readyState>=2);if(v){const f=Math.min(MXFRAMES-1,Math.floor(v.currentTime*MXFPS));if(f!==mxstate.frame){mxstate.frame=f;document.getElementById('mxTime').value=f;document.getElementById('mxTimeLbl').textContent=mxFmt(f);}}requestAnimationFrame(mxTick);}
/* ---------- AU x movement ---------- */
const cstate={emo:'all',move:'all',mode:'video',speed:0.5,playing:true,loop:true,frame:0};
const cgrid=document.getElementById('cgrid');
const CFPS=(CITEMS[0]&&CITEMS[0].fps)||24, CFRAMES=(CITEMS[0]&&CITEMS[0].frames)||24;
let comboVisible=[];
window.ATLAS_COMBOS=CITEMS;
function cFiltered(){return CITEMS.filter(d=>d.show!==false&&(cstate.emo==='all'||d.emotion===cstate.emo)&&(cstate.move==='all'||d.moveSlug===cstate.move));}
function cBind(v,src,poster){v.muted=true;v.loop=cstate.loop;v.playsInline=true;v.preload='none';if(poster)v.poster=poster;v.dataset.src=src;
 v.addEventListener('loadeddata',()=>{v.playbackRate=cstate.speed;try{v.currentTime=cstate.frame/CFPS;}catch(e){}if(cstate.playing)v.play().catch(()=>{});});}
function cHydrate(v){if(v.dataset.src&&!v.src){v.src=v.dataset.src;v.load();}}
function renderCombos(){
 cgrid.innerHTML='';comboVisible=[];
 const list=cFiltered();
 if(!list.length){cgrid.appendChild(el('div','empty',t('empty')));updateComboBar();return;}
 for(const d of list){
  const row=el('div','row');row.id='crow-'+d.slug;
  const meta=el('div','meta');meta.appendChild(el('div','combo',mtx(d,'label')));
  const s=el('div','src',tx(d,'source'));s.style.color=SRC_COLOR[d.source]||'#8a93a2';meta.appendChild(s);
  meta.appendChild(el('div','note',tx(d,'emotion')+' · '+mtx(d,'definition')));
  const mini=el('div','mini');
  const rp=el('button','',t('m_replay'));rp.onclick=()=>{cSetAllFrame(0,false);if(cstate.playing)cSetPlaying(true);row.querySelectorAll('video').forEach(v=>{cHydrate(v);try{v.currentTime=0;}catch(e){}v.play().catch(()=>{});});};
  const cp=el('button','',t('m_copy'));cp.onclick=()=>cCopyLink(d.slug);
  mini.appendChild(rp);mini.appendChild(cp);meta.appendChild(mini);row.appendChild(meta);
  for(const m of CMODELS){
   const cls=m.key==='facecap'?'fac':m.key==='avaturn'?'ava':'avs';
   const ok=!!d.support[m.key]&&(!d.rendered||d.rendered[m.key]!==false);
   const card=el('div','card '+cls+(ok?'':' off'));
   const h=el('div','h');const left=el('span');left.appendChild(el('span','dot'));left.appendChild(document.createTextNode(m.name));
   h.appendChild(left);h.appendChild(el('span','',cstate.mode==='video'?t('m_one_sec'):t('m_peak')));card.appendChild(h);
   if(!ok){card.appendChild(el('div','offbody',d.support[m.key]?t('m_missing'):t('m_no_body')));}
   else if(cstate.mode==='video'){
    const v=document.createElement('video');
    cBind(v,'media/combo/clips/'+m.key+'/'+d.moveSlug+'/'+d.auSlug+'.mp4','media/combo/stills/'+m.key+'/'+d.moveSlug+'/'+d.auSlug+'.webp');
    card.appendChild(v);comboVisible.push(v);
    card.onclick=()=>{if(v.paused)v.play().catch(()=>{});else v.pause();};
   } else {
    const im=el('img');im.loading='lazy';im.src='media/combo/stills/'+m.key+'/'+d.moveSlug+'/'+d.auSlug+'.webp';im.alt=m.name;card.appendChild(im);
   }
   row.appendChild(card);
  }
  cgrid.appendChild(row);
 }
 const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){e.target.querySelectorAll('video[data-src]').forEach(cHydrate);io.unobserve(e.target);}}},{rootMargin:'800px'});
 cgrid.querySelectorAll('.row').forEach(r=>io.observe(r));
 updateComboBar();
}
function updateComboBar(){
 const lbl=document.getElementById('cFrameLbl');if(!lbl)return;
 lbl.textContent=String(cstate.frame).padStart(2,'0')+' / '+CFRAMES;document.getElementById('cFrame').value=cstate.frame;
 document.getElementById('cSpeedLbl').textContent=cstate.speed.toFixed(2)+'×';
 document.getElementById('cPlay').textContent=cstate.playing?t('pb_play'):t('pb_pause');
 document.getElementById('cLoop').textContent=t('pb_loop')+'：'+(cstate.loop?t('pb_on'):t('pb_off'));
}
function cSetAllFrame(f,pause=true){cstate.frame=Math.max(0,Math.min(CFRAMES-1,f));if(pause)cSetPlaying(false);for(const v of comboVisible){cHydrate(v);try{v.currentTime=cstate.frame/CFPS;}catch(e){}}updateComboBar();}
function cSetPlaying(on){cstate.playing=on;for(const v of comboVisible){if(on)v.play().catch(()=>{});else v.pause();}updateComboBar();}
function cApplySpeed(){for(const v of comboVisible)v.playbackRate=cstate.speed;updateComboBar();}
function cSyncChips(k,v){document.querySelectorAll('[data-'+k+']').forEach(x=>x.classList.toggle('active',x.dataset[k]===v));}
function buildComboChips(){
 const bar=document.getElementById('cemos');if(!bar)return;bar.innerHTML='';
 const shown=CITEMS.filter(d=>d.show!==false);
 const all=el('button','chip',(LANG==='zh'?'全部 ':'All ')+shown.length);all.dataset.cemo='all';
 all.onclick=()=>{cstate.emo='all';cSyncChips('cemo','all');renderCombos();cSetHash();};bar.appendChild(all);
 for(const e of CEMOS){const n=shown.filter(d=>d.emotion===e.key).length;if(!n)continue;const b=el('button','chip',(LANG==='zh'?e.zh:e.en)+' '+n);b.dataset.cemo=e.key;
  b.onclick=()=>{cstate.emo=e.key;cSyncChips('cemo',e.key);renderCombos();cSetHash();};bar.appendChild(b);}
 const mb=document.getElementById('cmovebar');if(mb){mb.innerHTML='';
  const mAll=el('button','chip',(LANG==='zh'?'全部动作':'All moves'));mAll.dataset.cmove='all';
  mAll.onclick=()=>{cstate.move='all';cSyncChips('cmove','all');renderCombos();cSetHash();};mb.appendChild(mAll);
  for(const m of CMOVEDEFS){const n=shown.filter(d=>d.moveSlug===m.key).length;if(!n)continue;const b=el('button','chip',(LANG==='zh'?m.zh:m.en)+' '+n);b.dataset.cmove=m.key;
   b.onclick=()=>{cstate.move=m.key;cSyncChips('cmove',m.key);renderCombos();cSetHash();};mb.appendChild(b);}}
 cSyncChips('cemo',cstate.emo);cSyncChips('cmove',cstate.move);cSyncChips('cmode',cstate.mode);
}
document.querySelectorAll('[data-cmode]').forEach(b=>b.onclick=()=>{cstate.mode=b.dataset.cmode;cSyncChips('cmode',cstate.mode);renderCombos();cSetHash();});
document.getElementById('cPlay').onclick=()=>cSetPlaying(!cstate.playing);
document.getElementById('cPrev').onclick=()=>cSetAllFrame(cstate.frame-1);
document.getElementById('cNext').onclick=()=>cSetAllFrame(cstate.frame+1);
document.getElementById('cFrame').oninput=()=>cSetAllFrame(parseInt(document.getElementById('cFrame').value,10));
document.getElementById('cSpeed').oninput=()=>{cstate.speed=parseInt(document.getElementById('cSpeed').value,10)/100;cApplySpeed();};
document.getElementById('cLoop').onclick=()=>{cstate.loop=!cstate.loop;for(const v of comboVisible)v.loop=cstate.loop;updateComboBar();};
document.getElementById('cSync').onclick=()=>{cSetAllFrame(0,false);cSetPlaying(true);};
function cSetHash(slug){const p=new URLSearchParams();p.set('cemo',cstate.emo);p.set('cmove',cstate.move);p.set('cmode',cstate.mode);if(slug)p.set('cau',slug);history.replaceState(null,'','#'+p.toString());}
function cCopyLink(slug){cSetHash(slug);const url=location.href;(navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(()=>toast(t('copied'))).catch(()=>toast(url));}
function cTick(){const v=comboVisible.find(x=>!x.paused&&x.readyState>=2);if(v){const f=Math.min(CFRAMES-1,Math.floor(v.currentTime*CFPS));if(f!==cstate.frame){cstate.frame=f;document.getElementById('cFrame').value=f;document.getElementById('cFrameLbl').textContent=String(f).padStart(2,'0')+' / '+CFRAMES;}}requestAnimationFrame(cTick);}
init();
</script>

<script type="module">
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';

const DATA=(window.ATLAS_DATA||[]).filter(d=>d.rendered);
const EMOS=window.ATLAS_EMOS||[];
const URLS={facecap:'assets/facecap_viewer.glb',avaturn:'assets/avaturn.glb',avatarsdk:'assets/avatarsdk.glb'};
const HEADS={facecap:'Mesh_2',avaturn:'Head_Mesh',avatarsdk:'AvatarHead'};
let LANG=window.ATLAS_LANG||'zh';
const S=()=>(window.ATLAS_STR&&window.ATLAS_STR[LANG])||{};
const canvas=document.getElementById('liveCanvas');
const statusEl=document.getElementById('liveStatus');
const sel=document.getElementById('liveCombo');
const intEl=document.getElementById('liveIntensity');
const valEl=document.getElementById('liveVal');
const poseEls={headYaw:document.getElementById('headYaw'),headPitch:document.getElementById('headPitch'),gazeYaw:document.getElementById('gazeYaw'),gazePitch:document.getElementById('gazePitch')};
const poseVals={headYaw:document.getElementById('headYawVal'),headPitch:document.getElementById('headPitchVal'),gazeYaw:document.getElementById('gazeYawVal'),gazePitch:document.getElementById('gazePitchVal')};
let model='facecap', current=null, head=null, combo=null, pulsing=false;
const cache={};
const bySlug=new Map(DATA.map(d=>[d.slug,d])); combo=bySlug.get(document.getElementById('liveCombo').value)||DATA[0];

let renderer; try{renderer=new THREE.WebGLRenderer({canvas,antialias:true});}catch(err){setStatus('WebGL unavailable: '+err.message);throw err;}
renderer.setPixelRatio(Math.min(devicePixelRatio||1,2));
renderer.outputColorSpace=THREE.SRGBColorSpace;
renderer.toneMapping=THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure=1.05;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0x0b0c10);
const camera=new THREE.PerspectiveCamera(30,1,0.01,100);
const controls=new OrbitControls(camera,canvas); controls.enableDamping=true; controls.dampingFactor=0.08; controls.enablePan=false;
const pmrem=new THREE.PMREMGenerator(renderer);
scene.environment=pmrem.fromScene(new RoomEnvironment(),0.04).texture;
scene.add(new THREE.HemisphereLight(0xffffff,0x223344,0.7));
const key=new THREE.DirectionalLight(0xfff3e8,2.4); key.position.set(-2,3,4); scene.add(key);
const fill=new THREE.DirectionalLight(0xdde8ff,1.0); fill.position.set(3,1,3); scene.add(fill);
const rim=new THREE.DirectionalLight(0xffffff,1.4); rim.position.set(1,2,-4); scene.add(rim);

function setStatus(t){statusEl.textContent=t;}
function bounds(h){
 const pts=[]; const v=new THREE.Vector3();
 h.updateWorldMatrix(true,true);
 h.traverse(o=>{ if(o.isMesh&&o.geometry&&o.geometry.attributes&&o.geometry.attributes.position){
  const pos=o.geometry.attributes.position; const step=Math.max(1,Math.floor(pos.count/3000));
  for(let i=0;i<pos.count;i+=step){ v.fromBufferAttribute(pos,i); o.localToWorld(v); pts.push(v.clone()); }
 }});
 if(!pts.length){const b=new THREE.Box3().setFromObject(h);return {center:b.getCenter(new THREE.Vector3()),size:b.getSize(new THREE.Vector3())};}
 const xs=pts.map(p=>p.x).sort((a,b)=>a-b), ys=pts.map(p=>p.y).sort((a,b)=>a-b), zs=pts.map(p=>p.z).sort((a,b)=>a-b);
 const q=(a,f)=>a[Math.min(a.length-1,Math.max(0,Math.floor(f*(a.length-1))))];
 const lo={x:q(xs,.02),y:q(ys,.02),z:q(zs,.02)}, hi={x:q(xs,.98),y:q(ys,.98),z:q(zs,.98)};
 return {center:new THREE.Vector3((lo.x+hi.x)/2,(lo.y+hi.y)/2,(lo.z+hi.z)/2),size:new THREE.Vector3(hi.x-lo.x,hi.y-lo.y,hi.z-lo.z)};
}
function frame(h){
 const {center:c,size:s}=bounds(h);
 const d=Math.max(s.y,s.x)*2.6;
 controls.target.copy(c);
 camera.position.set(c.x, c.y+s.y*0.02, c.z+d);
 camera.near=Math.max(0.001,d/100); camera.far=d*30; camera.updateProjectionMatrix();
 controls.minDistance=d*0.55; controls.maxDistance=d*3.5; controls.update();
}
const RIGS=new Map();
const UP=new THREE.Vector3(0,1,0), RIGHT=new THREE.Vector3(1,0,0);
function driver(node){
 node.updateWorldMatrix(true,false);
 const pq=new THREE.Quaternion(); (node.parent||node).getWorldQuaternion(pq);
 const inv=pq.clone().invert();
 return {node, rest:node.quaternion.clone(), yaw:UP.clone().applyQuaternion(inv).normalize(), pitch:RIGHT.clone().applyQuaternion(inv).normalize()};
}
function rotate(d,yaw,pitch){
 d.node.quaternion.copy(d.rest)
  .premultiply(new THREE.Quaternion().setFromAxisAngle(d.yaw,yaw))
  .premultiply(new THREE.Quaternion().setFromAxisAngle(d.pitch,pitch));
}
function buildRig(m,root){
 const pick=(...names)=>{for(const n of names){const o=root.getObjectByName(n); if(o) return o;} return null;};
 const eyes=[]; let headNode, neck=null;
 if(m==='facecap'){
  headNode=pick('grp_transform');
  eyes.push(pick('grp_eyeLeft'),pick('grp_eyeRight'));
 } else {
  headNode=pick('Head');
  neck=pick(m==='avatarsdk'?'Neck1':'Neck','Neck');
  eyes.push(pick('LeftEye'),pick('RightEye'));
 }
 return {head:headNode?driver(headNode):null, neck:neck?driver(neck):null, eyes:eyes.filter(Boolean).map(driver)};
}
function resetRig(r){ if(!r) return; if(r.head) rotate(r.head,0,0); if(r.neck) rotate(r.neck,0,0); for(const e of r.eyes) rotate(e,0,0); }
function applyPose(){
 for(const k in poseEls) poseVals[k].textContent=Math.round(Number(poseEls[k].value))+'°';
 const rig=current?RIGS.get(model):null; if(!rig) return;
 const d=Math.PI/180;
 const hy=Number(poseEls.headYaw.value)*d, hp=-Number(poseEls.headPitch.value)*d;
 const gy=Number(poseEls.gazeYaw.value)*d, gp=-Number(poseEls.gazePitch.value)*d;
 const hs=rig.neck?0.6:1;
 if(rig.head) rotate(rig.head,hy*hs,hp*hs);
 if(rig.neck) rotate(rig.neck,hy*(1-hs),hp*(1-hs));
 for(const e of rig.eyes) rotate(e,gy,gp);
}
function apply(){
 if(!current||!combo) return;
 const w=Number(intEl.value)/100;
 valEl.textContent=w.toFixed(2);
 current.traverse(o=>{ if(o.morphTargetInfluences) o.morphTargetInfluences.fill(0); });
 const keys=combo.auKeys||{};
 const map=k=> model==='facecap'?k:(k.endsWith('_L')?k.slice(0,-2)+'Left':k.endsWith('_R')?k.slice(0,-2)+'Right':k);
 current.traverse(o=>{
  if(!o.morphTargetDictionary||!o.morphTargetInfluences) return;
  for(const [k,v] of Object.entries(keys)){
   const idx=o.morphTargetDictionary[map(k)];
   if(idx!==undefined) o.morphTargetInfluences[idx]=v*w;
  }
 });
}
async function loadModel(m){
 model=m;
 setStatus(S().live_loading||'Loading…');
 let gltf=cache[m];
 if(!gltf){
  gltf=await new GLTFLoader().loadAsync(URLS[m], xhr=>{
   if(xhr.total) setStatus((S().live_loading||'Loading…')+' '+Math.round(xhr.loaded/xhr.total*100)+'%');
  });
  cache[m]=gltf;
 }
 if(current) scene.remove(current);
 current=gltf.scene; scene.add(current);
 head=current.getObjectByName(HEADS[m]);
 if(!head){ let best=null,n=-1; current.traverse(o=>{ if(o.morphTargetDictionary){const k=Object.keys(o.morphTargetDictionary).length; if(k>n){n=k;best=o;}}}); head=best; }
 if(!RIGS.has(m)) RIGS.set(m,buildRig(m,current));
 resetRig(RIGS.get(m));
 frame(head||current);
 applyPose();
 apply();
 setStatus(S().live_ready||'Ready');
}
sel.onchange=()=>{combo=bySlug.get(sel.value);apply();};
document.querySelectorAll('.live-model').forEach(b=>b.onclick=()=>{
 document.querySelectorAll('.live-model').forEach(x=>x.classList.toggle('active',x===b));
 loadModel(b.dataset.model).catch(e=>{console.error(e);setStatus(S().live_error||'Load failed');});
});
intEl.oninput=()=>apply();
for(const k in poseEls) poseEls[k].addEventListener('input',applyPose);
document.getElementById('poseReset').onclick=()=>{for(const k in poseEls) poseEls[k].value=0;applyPose();};
document.getElementById('liveReset').onclick=()=>{intEl.value=0;apply();};
function ease(t){return t*t*(3-2*t);}
document.getElementById('livePulse').onclick=()=>{
 if(pulsing||!current) return; pulsing=true;
 const target=Number(intEl.value)||70, t0=performance.now(), dur=1000;
 const step=now=>{const p=Math.min(1,(now-t0)/dur); const tri=p<0.5?p*2:(1-p)*2; intEl.value=Math.round(target*ease(tri)); apply();
  if(p<1) requestAnimationFrame(step); else {intEl.value=target; apply(); pulsing=false;}};
 requestAnimationFrame(step);
};
window.addEventListener('atlas-lang',e=>{LANG=e.detail.lang; combo=bySlug.get(sel.value)||combo; apply(); setStatus(S().live_ready||'Ready');});
function resize(){const r=canvas.parentElement.getBoundingClientRect(); const w=Math.max(1,Math.floor(r.width)), h=Math.max(1,Math.floor(r.height)); renderer.setSize(w,h,false); camera.aspect=w/h; camera.updateProjectionMatrix();}
new ResizeObserver(resize).observe(canvas.parentElement); resize();
function animate(){controls.update();renderer.render(scene,camera);requestAnimationFrame(animate);} animate();
const q=new URLSearchParams(location.search); const startModel=(q.get('model')==='avaturn'||q.get('model')==='avatarsdk')?q.get('model'):'facecap';
if(q.get('combo')&&bySlug.has(q.get('combo'))){sel.value=q.get('combo'); combo=bySlug.get(sel.value);}
if(q.get('intensity')!==null){const v=Number(q.get('intensity')); if(!isNaN(v)) intEl.value=Math.max(0,Math.min(100,v));}
for(const k in poseEls){const v=q.get(k); if(v!==null&&!isNaN(+v)) poseEls[k].value=Math.max(+poseEls[k].min,Math.min(+poseEls[k].max,+v));}
document.querySelectorAll('.live-model').forEach(b=>b.classList.toggle('active',b.dataset.model===startModel));
loadModel(startModel).catch(e=>{console.error(e);setStatus(S().live_error||'Load failed');});
</script>

</body>
</html>"""

html = (TEMPLATE.replace("__STR__", json.dumps(STR, ensure_ascii=False))
        .replace("__DATA__", combos).replace("__EMOS__", emos).replace("__MODELS__", models)
        .replace("__MOVES__", moves).replace("__MGROUPS__", mgroups)
        .replace("__MSOPS__", msources).replace("__MMODELS__", mmodels)
        .replace("__XMOVES__", xmoves).replace("__XGROUPS__", xgroups)
        .replace("__XMODELS__", xmodels).replace("__MXFRAMES__", str(XDATA["frames"] - 1))
        .replace("__CITEMS__", citems).replace("__CEMOS__", cemos)
        .replace("__CMOVEDEFS__", cmovedefs).replace("__CMODELS__", cmodels))
p = os.path.join(ROOT, "index.html")
with open(p, "w") as f:
    f.write(html)
print("WROTE", p, len(html))
