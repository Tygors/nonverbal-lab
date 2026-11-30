# Nonverbal Lab · 非言语实验室

一个可复现的**非言语行为工作台**。四块内容：微表情 AU 图谱（三张脸 × 52 组）、微动作图谱（头/视线三模型 + 手臂/手指两 avatar）、Mixamo 动作库（8 个动作 × 2 avatar，含坐姿）、以及 AU × 头/视线微动作组合（4 × 3 × 3）。

**定位：** 教学与研究方法参照，不是识别器，不是测谎器，不做情绪诊断。

**路线：** 微表情 AU 图谱 → 微动作图谱（安全 FK 集合）→ Mixamo 日常动作库 → AU × 微动作组合 → 自触/体态（IK）→ AU 映射/可视化工具。

## 项目边界

- **做什么：** 把 AU 组合（CASME II 类、FACS/EMFACS 原型、MELAB 简化指南）以统一强度/时长渲染成 1 秒循环片段；把头/视线、手臂/手指微动作按 1 秒循环渲染；把 Mixamo 日常动作重定向成 3 秒全身片段；把 4 个 FACS 原型与 3 个头/视线动作组合成 1 秒片段；用工作台提供筛选、慢放、逐帧、多模型并排和实时 3D。
- **不做什么：**
  - 不声称微表情能测谎或诊断；Bond & DePaulo (2006) 的 54% 是系列引用的基线。
  - 不做真实案件、真实受害者、真实人物肖像。
  - 不把单个 AU 直接等同于情绪；页面必须保留“编码是外部解释”的说明。
- **开源范围：** 代码、数据、文档、演示媒体和三套模型 GLB 都随仓库提供；模型与 Mixamo 动画来源和限制见 `NOTICE.md`。原始 Mixamo FBX 不随仓库分发。

## 目录

```
web/                       React 19 + Vite 工作台（前端唯一源码）
.github/workflows/         Pages 部署 + PR CI
data/                      combos.json、au_map.json、movements.json、mixamo.json、combo_moves.json
scripts/                   渲染、合成、数据构建、Pages 组装脚本（Python/Blender/Node）
media/clips|stills/        AU 片段与静帧（156 段，24fps，1 秒）
media/move/                微动作片段与静帧（45 段）
media/mixamo/              Mixamo 片段与静帧（16 段，30fps，3 秒）
media/combo/               AU × 动作片段与静帧（36 段，24fps，1 秒）
media/compare/             情绪三列对比视频（Atlas 对比弹层使用）
assets/                    GLB 与贴图；来源见 NOTICE.md
docs/                      method.md（渲染方法）、research.md（文献与口径）
```

## 数据来源（写文案/加组合时以此为准）

- **CASME II objective classes**：Wang et al. 2017, *Objective Classes for Micro-Facial Expression Recognition*。7 个 AU 类；52 组合库中 33 段可渲（AU38/40 鼻翼无 ARKit 键，3 组合不可渲）。
- **FACS/EMFACS 原型**：Ekman 体系的基本情绪组合；具体组合随编码手册略有出入，页面注明“近似”。
- **MELAB 简化指南**：中科院心理所页面的 AU→情绪简化规则；它和 CASME II 的类定义有冲突，保留为对照，不当真值。
- **注意：** CASME II 自己标的是 AU 类（objective classes），不是情绪；III 类在文献里常被映射为 anger 或 repression，本项目统一放在 `negative`（负性/压抑）。
- **MA-52**：Guo et al. 2024, IEEE TCSVT，7 个身体部位 / 52 个细粒度微动作；数据仅限非商业科研申请，禁止分发，本项目只借分类学。
- **MUMIN**：Allwood et al. 2007，头部/视线/反馈的标注值；**McNeill**：手势类型与相位。微动作命名为中性动作，不直接等同情绪。
- **AU × 动作配对**：4 个 FACS 原型 × 3 个 MUMIN 风格头/视线动作；配对是可视化选择，不是已发表的联合编码标准。
- **Mixamo（Adobe）**：8 个动作（thinking/wave/pointing/talking/arguing/idle/idle-look-around/sit-idle）作为全身动作参照，不是研究编码；原始 FBX 不入库，渲染媒体随仓库分发。

## 渲染口径

- 三模型：`facecap`（合成 CG 头，52 键）、`avaturn`（女，72 键）、`avatarsdk`（男，66 键）。
- 关键帧 1 秒 / 24fps：0–4 帧中性，5–10 上升，11–18 保持，19–23 回落，24 中性；只渲唯一帧，合成时展开。
- 演示强度 **0.7**（可读）；真实微表情约 0.1–0.3、0.1–0.5 秒。页面必须说明这一点。
- 键名：facecap 是 ARKit 风格（`mouthSmile_L`），两个 avatar 是 camelCase（`mouthSmileLeft`），且分散在 head/eyes/eyelashes/teeth/tongue 多个网格，需跨网格同步。
- 微动作：`scripts/movements_data.py` 用语义通道（headPitch/gazeYaw/armRaise/elbowBend/fingerCurl…）定义运动；`render_move.py` 把世界轴转到骨骼父空间、按父先子后应用，每帧重置。facecap 无身体；两个 avatar 的视线改用 `eyeLook*` morph（眼骨支点不在眼球中心）。手臂从 T-pose 先落到 `armLower≈62°`。
- 屈肘/腕/指必须用骨骼局部铰链轴（ForeArm local Z、Hand local Y、finger local X），不能用世界轴；肩/头/颈仍用世界轴。wave 需要 `armTwist≈80°` 把肘平面转正。
- Mixamo：`scripts/mixamo_data.py` 定义 8 个动作；`render_mixamo.py` 从 FBX 按世界朝向重定向（`q_cur · q_rest_anim⁻¹ · q_rest_avatar`），30fps、每段前 90 帧 = 3 秒、600×734 全身机位。忽略 Hips 位移，预览原地播放；不做 IK/碰撞/布料。坐姿 `sit_idle` 用静态 set：按鞋底最低点放地面，座面在 `Hips` 下 0.11m，凳子/地面为程序生成。原始 FBX 只在 `local/experiments/mixamo/`。
- AU × 动作：`combo_pairs_data.py` 选 4 个 FACS 原型 × 3 个头/视线动作；`render_move.py --combo <au_slug>` 在每帧重置后先应用动作，再叠加 AU morph（强度 0.7，24 帧包络）；三模型都支持头/视线组合。输出 `media/combo/`。

## 工作台（web/）

- **技术栈**：React 19 + TypeScript + Vite 8 + Tailwind CSS 4 + Radix primitives + Motion；`three@0.160.0` 用于 Live 3D；TanStack Query + Zod 在运行时校验四个 JSON 目录；`cmdk` 命令面板、`sonner` toast、`fuse.js` 搜索。
- **工作区**：Atlas、Micro-movements、Mixamo、AU × Moves、Live 3D、About；顶部切换器（桌面）+ 底部 tabs（移动端）。
- **布局**：左侧筛选/列表，右侧同步舞台 + 统一 Transport + Details 面板；移动端筛选抽屉。
- **播放器**：`src/player/PlayerProvider.tsx` 是唯一播放引擎；24fps/24 帧循环、30fps/90 帧 Mixamo 单次播放、静帧共用。一个 leader 驱动帧号，其他视频 seek 校正；`step()` 从当前视频帧 ±1。
- **URL 状态**：`?view=atlas|movements|mixamo|au-moves|live|about&item=...&emotion=...&source=...&group=...&movement=...&mode=video|still&lang=en|zh`；Live 额外用 `model/item/intensity/headYaw/headPitch/gazeYaw/gazePitch`。筛选用 `replaceState`，切视图/条目用 `pushState`。
- **旧链接迁移**：`src/data/legacy.ts` 把旧 `?only=live|lab|moves|mixamo|combo` 和 `#emo/src/combo`、`#mgroup/msrc/move`、`#mxgroup/mx`、`#cemo/cmove/cau` 映射到新 query。旧 hash 里的字面 `+` 会被保留。
- **双语**：`src/i18n/dict.ts` 为英文/中文完整字典；数据用 `labelZh/En`、`definitionZh/En`、`noteZh/En`；默认英文，`?lang` > localStorage（兼容 `atlas-lang-v2`）> en；同步 `<html lang>`。
- **Live 3D**：`src/live/viewer.ts` 是 imperative three.js viewer（GLB 缓存、PMREM/RoomEnvironment、OrbitControls、morph、头/颈 60/40、眼骨/视线、facecap `grp_transform`）；`LiveStage` 懒加载 three/GLB，处理 StrictMode、dispose、context loss。
- **About**：双语 Overview/Method/Research/Run/License，承载免责声明与许可链接。
- **页面来源**：`web/index.html` + `web/src/`；旧根 `index.html` 与 `scripts/build_site.py` 已删除（Git 历史保留）。改页面只改 `web/`。

## 构建与部署

```bash
# 开发
cd web && npm install && npm run dev        # http://localhost:5173/

# 生产构建 + 组装 Pages artifact
npm run build:site                          # 在 web/ 内；输出 ../dist

# 本地预演组装结果（Range 服务器）
python3 scripts/serve.py 8010 --root dist
```

- 本地服务按需启动，不常驻；验证完关掉 5173/8010/8011。完整启动/停止命令见 `docs/local-dev.md`。
- `.github/workflows/deploy.yml`：push main 后跑 typecheck、Vitest、Vite build、`scripts/assemble_dist.mjs`，上传 `dist/` 到 Pages。
- `.github/workflows/ci.yml`：PR 上跑 typecheck、Vitest、build。
- Pages Source 必须是 **GitHub Actions**（一次性设置）。站点 URL 仍是 <https://tygors.github.io/nonverbal-lab/>。
- `scripts/assemble_dist.mjs` 只复制 `git ls-files` 里的 `data/ media/ assets/ docs/` 与许可文件；排除 `local/`、`media/_raw*`、`.fbx`；发现这些直接失败。
- 应用使用相对资源路径（Vite build base `./`），因此 `/nonverbal-lab/` 和本地静态服务器都能工作。

## 常用命令

```bash
# 前端
cd web && npm install
npm run dev
npm run typecheck
npm test
npm run build:site

# AU
blender -b -P scripts/render_facecap.py
blender -b -P scripts/render_avatar.py -- assets/avaturn.glb avaturn
blender -b -P scripts/render_avatar.py -- assets/avatarsdk.glb avatarsdk
python3 scripts/compose.py

# 微动作
blender -b -P scripts/render_move.py -- --glb assets/facecap.glb --tag facecap --slug all
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_move.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_move.py
python3 scripts/build_move_data.py

# Mixamo（需要自备 FBX 放 local/experiments/mixamo/）
blender -b -P scripts/render_mixamo.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_mixamo.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_mixamo.py
python3 scripts/build_mixamo_data.py

# AU × 头/视线动作（示例一对；整套按 combo_pairs_data.py 循环）
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
python3 scripts/compose_combo.py
python3 scripts/build_combo_data.py
```

## 许可与署名

- 代码：MIT（`LICENSE`）。
- 数据（`data/`）：CC BY 4.0（`DATA-LICENSE.md`），需署名来源论文/页面。
- 演示媒体：由本项目渲染，随仓库分发；模型与 Mixamo 动画来源和限制见 `NOTICE.md`。
- 第三方模型：三套 GLB **随仓库提供**（`assets/`）。facecap 的 three.js 素材许可在 three.js issue #23089 中被标为缺失，只有示例页署名；Avaturn/AvatarSDK 来自 MIT 的 TalkingHead 仓库，但原始头像条款需自行确认。发布/商用前请核对 `NOTICE.md`。
- Mixamo：8 个动画来自 Adobe Mixamo，按条款不能把原始 FBX 作为独立资产转发，因此 **FBX 不入库**；仓库只含本项目渲染的 `media/mixamo/` 演示媒体（坐姿另含程序生成的凳子和地面）。
- Web 依赖：React/Vite/Tailwind/Radix/Motion/TanStack Query/three.js 等通过 npm 安装，遵循各自许可；`three` 的 MIT 许可文本随 Pages artifact 复制到 `THIRD_PARTY_LICENSES/`。

## 当前状态（2026-11-30，v0.5）

- **工作台**：React/Vite 重做完成；6 个工作区、统一播放器、筛选/搜索、命令面板、键盘、聚焦/对比弹层、中英、旧链接迁移；Vite build + Pages Actions 组装。
- AU：52 组合 × 3 模型 = 156 段 1 秒片段；7 个情绪的三列对比视频；基础键静帧两套。
- 微动作：11 条头/视线 × 3 模型 + 6 条手臂/手指 × 2 avatar = 45 段 1 秒片段；facecap 手臂行是灰色“无身体”占位。
- Mixamo：8 条 × 2 avatar = 16 段 3 秒 / 30fps 全身片段（7 个站立 + 坐姿静坐）。
- AU × 动作：4 个 FACS 原型 × 3 个头/视线动作 × 3 模型 = 36 段 1 秒 / 24fps 片段。
- Live 3D：三套 GLB 实时加载，强度 0–1 连续滑杆、Pulse、模型/组合切换；头/颈/视线滑杆直接驱动 Mixamo 骨骼，姿态可归零。
- 已发布：<https://github.com/Tygors/nonverbal-lab> · <https://tygors.github.io/nonverbal-lab/>
- 下一步：把 AU × 动作扩展到手臂/身体（两套 avatar），再处理自触/抱臂/坐姿过渡/道具的 IK 与场景；手臂 IK 原型在 `local/experiments/ik/`，腕/肩和 SDK 手骨偏移仍未解决。
- 已知限制：facecap 没有身体/手；AU × 动作目前只覆盖头/视线；自触、抱臂、坐姿过渡、道具类未上线；坐姿目前是静态静坐（凳子/地面程序生成）；预渲染片段强度固定 0.7，连续强度和姿态只在 Live 3D 里可调；Mixamo 为 3 秒节选、非循环、无根位移。

## 规则

- 不声称微表情能测谎或诊断；Bond & DePaulo (2006) 的 54% 是基线。
- 不要把旧 `media/` 或旧 GIF 搬回工作台；工作台直接读现有媒体。
- 公开仓库保持干净；新实验放 `local/`；原始 Mixamo FBX 不入库。
- 默认英文；中文是可选切换，不要改回去。
- 代码/字段英文；页面文案不出现平台名（不写抖音/小红书等）。
