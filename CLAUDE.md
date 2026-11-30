# Nonverbal Lab · 非言语实验室

一个可复现的**非言语行为工具集**。第一块是微表情 AU 图谱：把学术界/通用编码体系里的动作单元组合，渲染到三张不同的脸上，放在同一个网页里调速、逐帧、对比。第二块是微动作图谱：头/视线（三模型）和手臂/手指（两套 avatar）。第三块是 Mixamo 动作库：8 个动作（含坐姿）重定向到两套 avatar。第四块是 AU × 头/视线微动作：表情 morph 与头/视线骨骼在同一条时间轴。

**定位：** 教学与研究方法参照，不是识别器，不是测谎器，不做情绪诊断。

**路线：** 微表情 AU 图谱 → 微动作图谱（安全 FK 集合）→ Mixamo 日常动作库 → AU × 微动作组合 → 自触/体态（IK）→ AU 映射/可视化工具。

## 项目边界

- **做什么：** 把 AU 组合（CASME II 类、FACS/EMFACS 原型、MELAB 简化指南）以统一的强度/时长渲染成 1 秒循环片段；把头/视线、手臂/手指微动作按 1 秒循环渲染；把 Mixamo 日常动作重定向成 3 秒全身片段；把 4 个 FACS 原型与 3 个头/视线动作组合成 1 秒片段；提供筛选、慢放、逐帧、多模型并排的网页。
- **不做什么：**
  - 不声称微表情能测谎或诊断；Bond & DePaulo (2006) 的 54% 是系列引用的基线。
  - 不做真实案件、真实受害者、真实人物肖像。
  - 不把单个 AU 直接等同于情绪；页面必须保留“编码是外部解释”的说明。
- **开源范围：** 代码、组合数据、文档、演示媒体和三套模型 GLB 都随仓库提供；模型与 Mixamo 动画来源和限制见 `NOTICE.md`。原始 Mixamo FBX 不随仓库分发。

## 目录

```
data/            combos.json、au_map.json、movements.json、mixamo.json、combo_moves.json
scripts/         渲染、合成、建站脚本（Python + Blender）；微动作用 render_move.py/compose_move.py/build_move_data.py，Mixamo 用 render_mixamo.py/compose_mixamo.py/build_mixamo_data.py，AU × 动作用 render_move.py --combo + compose_combo.py/build_combo_data.py
media/clips/     <model>/<emotion>/<slug>.mp4（600×734，无烧字）
media/stills/    <model>/<emotion>/<slug>.webp（480 宽，峰值帧）
media/move/      <model>/<group>/<slug>.mp4 + stills（头/视线 + 手臂/手指）
media/mixamo/    <model>/<slug>.mp4 + stills（30fps，3 秒节选，600×734）
media/combo/     <model>/<move>/<au>.mp4 + stills（24fps，1 秒）
media/compare/   <emotion>.mp4（三列同步对比）
media/sheets/    基础键表、静帧对比表
docs/            research.md（文献与口径）、method.md（渲染方法）
assets/          三个 GLB 与贴图 + 来源说明
index.html       由 scripts/build_site.py 生成，勿手改
```

## 数据来源（写文案/加组合时以此为准）

- **CASME II objective classes**：Wang et al. 2017, *Objective Classes for Micro-Facial Expression Recognition*。7 个 AU 类，52 组合库中的 33 段可渲（AU38/40 鼻翼无 ARKit 键，3 组合不可渲）。
- **FACS/EMFACS 原型**：Ekman 体系的基本情绪组合；具体组合随编码手册略有出入，页面注明“近似”。
- **MELAB 简化指南**：中科院心理所页面的 AU→情绪简化规则；它和 CASME II 的类定义有冲突，保留为对照，不当真值。
- **注意：** CASME II 自己标的是 AU 类（objective classes），不是情绪；III 类在文献里常被映射为 anger 或 repression，本项目统一放在 `negative`（负性/压抑）。
- **MA-52**：Guo et al. 2024, IEEE TCSVT，7 个身体部位 / 52 个细粒度微动作；数据仅限非商业科研申请，禁止分发，本项目只借分类学。
- **MUMIN**：Allwood et al. 2007，头部/视线/反馈的标注值；**McNeill**：手势类型（beat/deictic/iconic/metaphoric）与相位。微动作命名为中性动作，不直接等同情绪。
- **AU × 动作配对**：4 个 FACS 原型 × 3 个 MUMIN 风格头/视线动作；配对是可视化选择，不是已发表的联合编码标准。
- **Mixamo（Adobe）**：8 个动作（thinking/wave/pointing/talking/arguing/idle/idle-look-around/sit-idle）作为全身动作参照，不是研究编码；原始 FBX 不入库，渲染媒体随仓库分发。

## 渲染口径

- 三模型：`facecap`（合成 CG 头，52 键）、`avaturn`（女，72 键）、`avatarsdk`（男，66 键）。
- 关键帧 1 秒 / 24fps：0–4 帧中性，5–10 上升，11–18 保持，19–23 回落，24 中性；只渲唯一帧，合成时展开。
- 演示强度 **0.7**（可读）；真实微表情约 0.1–0.3、0.1–0.5 秒。页面必须说明这一点。
- 键名：facecap 是 ARKit 风格（`mouthSmile_L`），两个 avatar 是 camelCase（`mouthSmileLeft`），且分散在 head/eyes/eyelashes/teeth/tongue 多个网格，需跨网格同步。
- 微动作：`scripts/movements_data.py` 用语义通道（headPitch/gazeYaw/armRaise/elbowBend/fingerCurl…）定义运动；`render_move.py` 把世界轴转到骨骼父空间、按父先子后应用，每帧重置。facecap 无身体；两个 avatar 的视线改用 `eyeLook*` morph（眼骨支点不在眼球中心）。手臂从 T-pose 先落到 `armLower≈62°`。
- Mixamo：`scripts/mixamo_data.py` 定义 8 个动作；`render_mixamo.py` 从 FBX 按世界朝向重定向（`q_cur · q_rest_anim⁻¹ · q_rest_avatar`），30fps、每段前 90 帧 = 3 秒、600×734 全身机位。忽略 Hips 位移，预览原地播放；不做 IK/碰撞/布料。坐姿 `sit_idle` 用静态 set：按鞋底最低点放地面，座面在 `Hips` 下 0.11m，凳子/地面为程序生成。原始 FBX 只在 `local/experiments/mixamo/`。
- AU × 动作：`combo_pairs_data.py` 选 4 个 FACS 原型 × 3 个头/视线动作；`render_move.py --combo <au_slug>` 在每帧重置后先应用动作，再叠加 AU morph（强度 0.7，24 帧包络）；三模型都支持头/视线组合。输出 `media/combo/`。

## 页面

- `index.html` 由 `scripts/build_site.py` 生成；改页面请改脚本再重新生成。
- **Live 3D**：three.js（vendored 在 `assets/vendor/`）直接加载 GLB，滑杆实时改 morph target；`?only=live&model=avaturn&combo=...&intensity=30` 可深链。需要 HTTP/Pages，`file://` 不能加载模块。
- 交互：情绪/身体部位 + 来源筛选、动画/静帧、0.1–1× 速度、逐帧、同步播放、三列对比、点击放大、可分享 hash；`#mgroup=&msrc=&mmode=&move=` 是微动作深链，`?only=moves` 只看微动作；`#mxgroup=&mx=` 是 Mixamo 深链，`?only=mixamo` 只看动作库。Mixamo 片段单次播放（非循环），可重播。
- Mixamo 区块两列（Avaturn/AvatarSDK），手势/说话/基线/坐姿分组，3 秒时间轴、0.25–1×、循环开关默认关闭、同步播放。
- AU × 动作区块三列（facecap/Avaturn/AvatarSDK），按表情/动作筛选，1 秒循环、0.1–1×、逐帧、同步；`#cemo=&cmove=&cmode=&cau=` 是深链，`?only=combo` 只看该区块。
- 单页双语（`data-i18n` + `STR`），默认英文；中文由右上角切换或 `?lang=zh`。代码/字段英文；不出现平台名（不写抖音/小红书等）。

## 许可与署名

- 代码：MIT（`LICENSE`）。
- 数据（`data/`）：CC BY 4.0（`DATA-LICENSE.md`），需署名来源论文/页面。
- 演示媒体：由本项目渲染，随仓库分发；模型与 Mixamo 动画来源和限制见 `NOTICE.md`。
- 第三方模型：三套 GLB **随仓库提供**（`assets/`）。facecap 的 three.js 素材许可在 three.js issue #23089 中被标为缺失，只有示例页署名；Avaturn/AvatarSDK 来自 MIT 的 TalkingHead 仓库，但原始头像条款需自行确认。发布/商用前请核对 `NOTICE.md`。
- Mixamo：8 个动画来自 Adobe Mixamo，按条款不能把原始 FBX 作为独立资产转发，因此 **FBX 不入库**；仓库只含本项目渲染的 `media/mixamo/` 演示媒体（坐姿另含程序生成的凳子和地面）。

## 常用命令

```bash
# 预览页面（Range 版静态服务器，逐帧/拖动依赖它；会屏蔽 local/ 和点文件）
cd nonverbal-lab && python3 scripts/serve.py 8010

# 重新生成页面
python3 scripts/build_site.py

# 渲染（需要 Blender 5.x + 模型文件在 assets/）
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

# Mixamo 动作（需要自备 FBX 放 local/experiments/mixamo/）
blender -b -P scripts/render_mixamo.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_mixamo.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_mixamo.py
python3 scripts/build_mixamo_data.py

# AU × 头/视线动作（示例一对；整套按 combo_pairs_data.py 循环）
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
python3 scripts/compose_combo.py
python3 scripts/build_combo_data.py
```

## 当前状态（2026-11-30，v0.4）

- AU：52 组合 × 3 模型 = 156 段 1 秒片段；7 个情绪的三列对比视频；基础键静帧两套。
- 微动作：11 条头/视线 × 3 模型 + 6 条手臂/手指 × 2 avatar = 45 段 1 秒片段；页面 `#moves` 支持身体部位/来源筛选、同步、调速、逐帧、中英深链；facecap 手臂行是灰色“无身体”占位。
- Mixamo 动作：8 条 × 2 avatar = 16 段 3 秒 / 30fps 全身片段（7 个站立 + 坐姿静坐）；页面 `#mixamo` 分组筛选、双列同步、3 秒时间轴、0.25–1×、单次播放/重播；原始 FBX 不入库。
- AU × 动作：4 个 FACS 原型 × 3 个头/视线动作 × 3 模型 = 36 段 1 秒 / 24fps 片段；页面 `#combo` 按表情/动作筛选、三列同步、逐帧、中英深链。
- Live 3D 已上线：三套 GLB 实时加载，强度 0–1 连续滑杆、Pulse、模型/组合切换；头/颈/视线滑杆直接驱动 Mixamo 骨骼，姿态可归零。
- 已发布：<https://github.com/Tygors/nonverbal-lab> · <https://tygors.github.io/nonverbal-lab/>
- 中英双语页面已上线（单页切换），README 中英两份。
- 下一步：把 AU × 动作扩展到手臂/身体（两套 avatar），再处理自触/抱臂/坐姿过渡/道具的 IK 与场景；手臂 IK 原型在 `local/experiments/ik/`，腕/肩和 SDK 手骨偏移仍未解决。
- 已知限制：facecap 没有身体/手；AU × 动作目前只覆盖头/视线；自触、抱臂、坐姿过渡、道具类未上线；坐姿目前是静态静坐（凳子/地面程序生成）；预渲染片段强度固定 0.7，连续强度和姿态只在 Live 3D 里可调；Mixamo 为 3 秒节选、非循环、无根位移。
