# Nonverbal Lab · 非言语实验室

一个可复现的**非言语行为工具集**。第一块是微表情 AU 图谱：把学术界/通用编码体系里的动作单元组合，渲染到三张不同的脸上，放在同一个网页里调速、逐帧、对比。第二块是微动作图谱：头/视线（三模型）、手臂/手指和单手自触（两套 avatar），复用 Mixamo 骨架与 IK。

**定位：** 教学与研究方法参照，不是识别器，不是测谎器，不做情绪诊断。

**路线：** 微表情 AU 图谱 → 微动作图谱（Mixamo 骨架，安全 FK 集合）→ 自触/体态（IK）→ AU 映射/可视化工具。

## 项目边界

- **做什么：** 把 AU 组合（CASME II 类、FACS/EMFACS 原型、MELAB 简化指南）以统一的强度/时长渲染成 1 秒循环片段；把头/视线、手臂/手指和单手自触微动作按 1 秒循环渲染；提供按情绪/身体部位、来源筛选、慢放、逐帧、三模型并排的网页。
- **不做什么：**
  - 不声称微表情能测谎或诊断；Bond & DePaulo (2006) 的 54% 是系列引用的基线。
  - 不做真实案件、真实受害者、真实人物肖像。
  - 不把单个 AU 直接等同于情绪；页面必须保留“编码是外部解释”的说明。
- **开源范围：** 代码、组合数据、文档、演示媒体和三套模型 GLB 都随仓库提供；模型来源与限制见 `NOTICE.md`。

## 目录

```
data/            combos.json（AU 组合）、au_map.json、movements.json（微动作定义 + 运动通道）
scripts/         渲染、合成、建站脚本（Python + Blender）；微动作用 render_move.py/render_move_ik.py/compose_move.py/build_move_data.py
media/clips/     <model>/<emotion>/<slug>.mp4（600×734，无烧字）
media/stills/    <model>/<emotion>/<slug>.webp（480 宽，峰值帧）
media/move/      <model>/<group>/<slug>.mp4 + stills（头/视线 + 手臂/手指 + 单手自触）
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

## 渲染口径

- 三模型：`facecap`（合成 CG 头，52 键）、`avaturn`（女，72 键）、`avatarsdk`（男，66 键）。
- 关键帧 1 秒 / 24fps：0–4 帧中性，5–10 上升，11–18 保持，19–23 回落，24 中性；只渲唯一帧，合成时展开。
- 演示强度 **0.7**（可读）；真实微表情约 0.1–0.3、0.1–0.5 秒。页面必须说明这一点。
- 键名：facecap 是 ARKit 风格（`mouthSmile_L`），两个 avatar 是 camelCase（`mouthSmileLeft`），且分散在 head/eyes/eyelashes/teeth/tongue 多个网格，需跨网格同步。
- 微动作：FK 片段定义在 `scripts/movements_data.py`，用语义通道（headPitch/gazeYaw/armRaise/elbowBend/fingerCurl…）定义运动；`render_move.py` 把世界轴转到骨骼父空间、按父先子后应用，每帧重置。facecap 无身体；两个 avatar 的视线改用 `eyeLook*` morph（眼骨支点不在眼球中心）。手臂从 T-pose 先落到 `armLower≈62°`；单手掌自触用 `scripts/render_move_ik.py` 的 IK 目标 + 肘 pole（angle 180）+ 手局部旋转/手指屈曲。

## 页面

- `index.html` 由 `scripts/build_site.py` 生成；改页面请改脚本再重新生成。
- **Live 3D**：three.js（vendored 在 `assets/vendor/`）直接加载 GLB，滑杆实时改 morph target；`?only=live&model=avaturn&combo=...&intensity=30` 可深链。需要 HTTP/Pages，`file://` 不能加载模块。
- 交互：情绪/身体部位 + 来源筛选、动画/静帧、0.1–1× 速度、逐帧、同步播放、三列对比、点击放大、可分享 hash；`#mgroup=&msrc=&mmode=&move=` 是微动作深链，`?only=moves` 只看微动作。
- 单页双语（`data-i18n` + `STR`），默认英文；中文由右上角切换或 `?lang=zh`。代码/字段英文；不出现平台名（不写抖音/小红书等）。

## 许可与署名

- 代码：MIT（`LICENSE`）。
- 数据（`data/`）：CC BY 4.0（`DATA-LICENSE.md`），需署名来源论文/页面。
- 演示媒体：由本项目渲染，随仓库分发；模型来源与限制见 `NOTICE.md`。
- 第三方模型：三套 GLB **随仓库提供**（`assets/`）。facecap 的 three.js 素材许可在 three.js issue #23089 中被标为缺失，只有示例页署名；Avaturn/AvatarSDK 来自 MIT 的 TalkingHead 仓库，但原始头像条款需自行确认。发布/商用前请核对 `NOTICE.md`。

## 常用命令

```bash
# 预览页面
cd nonverbal-lab && python3 -m http.server 8010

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
blender -b -P scripts/render_move_ik.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_move_ik.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_move.py
python3 scripts/build_move_data.py
```

## 当前状态（2026-11-30）

- AU：52 组合 × 3 模型 = 156 段 1 秒片段；7 个情绪的三列对比视频；基础键静帧两套。
- 微动作：20 条定义、51 段 1 秒片段——头/视线 11 条 ×3 模型 + 手臂/手指 6 条 ×2 avatar + 单手自触 3 条 ×2 avatar；页面 `#moves` 支持身体部位/来源筛选、同步、调速、逐帧、中英深链；facecap 手臂/自触行是灰色“无身体”占位。
- Live 3D 已上线：三套 GLB 实时加载，强度 0–1 连续滑杆、Pulse、模型/组合切换；头/颈/视线滑杆直接驱动 Mixamo 骨骼，姿态可归零。
- 已发布：<https://github.com/Tygors/nonverbal-lab> · <https://tygors.github.io/nonverbal-lab/>
- 中英双语页面已上线（单页切换），README 中英两份。
- 下一步：单手自触（摸鼻/遮嘴/托腮）已用 IK 跑通；抱臂/坐姿/道具还需要更好的目标、碰撞体和场景，再扩 MA-52 剩余 E/F/G 类。
- 已知限制：facecap 没有身体/手；抱臂、坐姿、道具类未做；预渲染片段强度固定 0.7，连续强度和姿态只在 Live 3D 里可调。
