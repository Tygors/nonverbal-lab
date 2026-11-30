# 非言语实验室 · Nonverbal Lab

**一个开放的面部动作单元图谱：52 组 FACS/AU 组合，在三个合成头部上渲染成 1 秒循环——外加微动作、Mixamo 动作、AU × 动作组合和一个实时 3D 舞台。**

[English](README.md) · **[在线演示 →](https://tygors.github.io/nonverbal-lab/)** · [渲染方法](docs/method.md) · [数据](data/)

![三个合成头部同步演示同一个 AU 组合](screenshots/hero_compare.gif)

CG 头（facecap）、女 avatar（Avaturn）和男 avatar（AvatarSDK）在同一时间轴上同步演示同一个 AU 组合。每段都是免费的 1 秒 / 24fps 循环；[在线工作台](https://tygors.github.io/nonverbal-lab/) 提供筛选、慢放、逐帧、并排对比和实时 3D。

![Nonverbal Lab 工作台](screenshots/hero.png)

## 仓库里有什么

- **156 段 AU 片段**：52 组组合 × 3 个模型（`facecap`、`Avaturn`、`AvatarSDK`），24fps，600×734，无烧字标签。
- **45 段微动作片段**：头/视线 11 条 × 3 模型，手臂/手指 6 条 × 2 avatar，1 秒 / 24fps。facecap 没有身体，手臂/手指位置显示禁用占位。
- **16 段 Mixamo 片段**：思考、挥手、指向、说话、争辩、静立、环顾，以及中性凳子上的坐姿静坐，重定向到 Avaturn / AvatarSDK；30fps，从更长原片中取 3 秒。
- **36 段 AU × 微动作片段**：4 个 FACS 原型 × 3 个头/视线动作（点头 / 歪头 / 视线回避）× 3 个模型，1 秒 / 24fps；表情 morph 与头/视线骨骼在同一时间轴采样。
- **工作台 UI**：Atlas、微动作、Mixamo、AU × 动作、实时 3D、关于，共 6 个工作区；左侧筛选/列表、右侧同步舞台、统一播放条、聚焦/对比弹层、命令面板、键盘快捷键、中英双语和可分享 URL。
- **Live 3D**：加载三套 GLB，选组合、拖强度 0–1；头/颈/视线滑杆直接转骨架；Pulse 走一遍 1 秒起落。
- **数据**：`data/combos.json`（55 条，52 条可渲）、`data/au_map.json`、`data/movements.json`（17 条）、`data/mixamo.json`（8 条）、`data/combo_moves.json`（12 组）。
- **模型**：三个 GLB 和 facecap 贴图在 `assets/`，可以直接重渲。

## 工作台

Web 应用在 [`web/`](web/)，使用 React 19、TypeScript、Vite、Tailwind CSS、Radix primitives 和 Motion。页面运行时读取四个 JSON 目录，媒体仍从仓库相对路径加载。

- **一次只看一个工作区**：顶部切换器 + 移动端底部 tabs 取代原来的长页。
- **统一播放器**：24fps/24 帧循环、30fps/90 帧 Mixamo 单次播放和静帧共用同一套播放/同步逻辑。
- **URL 状态**：`?view=atlas&item=casme2_AU6%2B12&emotion=happiness&mode=video`（其余视图同理；实时 3D 用 `model`、`item`、`intensity`、`headYaw`、`gazeYaw` 等）。旧的 `?only=*` 和 `#...` 链接会自动迁移。
- **键盘**：Space 播放/暂停，←/→ 逐帧，R 重播，L 循环，`/` 或 ⌘K 搜索，1–6 切工作区，`?` 快捷键。
- **不需要重渲**：工作台直接读取现有 `data/` 与 `media/`。

### 快速开始

工作台需要 Node 24 或更新版本；Python 3、Blender 5.x 和 ffmpeg 只在重渲媒体时需要。

```bash
cd web
npm install
npm run dev
# http://localhost:5173/
```

生产构建与本地预览：

```bash
cd web
npm run build:site          # Vite 构建 + 把 data/media/assets 组装到 ../dist
cd ..
python3 scripts/serve.py 8010 --root dist
# http://localhost:8010/ — 支持 Range，逐帧和拖动可用
```

这些服务**按需启动**，`Ctrl-C` 停止，不需要常驻。详细命令见 [docs/local-dev.md](docs/local-dev.md)。

部署：push 到 `main` 后，[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) 会构建应用、组装被跟踪的 `data/`、`media/`、`assets/`，并把 `dist/` 发布到 GitHub Pages。Pages 的 Source 需设为 **GitHub Actions**（一次性设置）。应用使用相对路径，所以在 `/nonverbal-lab/` 和本地服务器下都能工作。

![微动作工作区](screenshots/moves.png)

![Mixamo 工作区](screenshots/mixamo.png)

![AU × 微动作工作区](screenshots/combo.png)

![实时 3D](screenshots/live.png)

## 目录

```
web/                       React/Vite 工作台源码
.github/workflows/         Pages 部署 + PR CI
data/combos.json           55 条 AU 组合（52 条可渲），中英字段
data/au_map.json           AU → ARKit 键的映射
data/movements.json        17 条微动作定义、支持矩阵与运动通道
data/mixamo.json           8 条 Mixamo 动作记录、分组、原片/节选长度
data/combo_moves.json      12 组 AU × 动作记录
media/clips/               156 段干净的 1 秒 MP4（600×734），按模型/情绪分目录
media/stills/              峰值帧 WebP，兼作视频封面
media/move/                45 段微动作片段与静帧
media/mixamo/              16 段 Mixamo 片段与静帧（两套 avatar，30fps，3 秒）
media/combo/               36 段 AU × 动作片段与静帧（三模型，24fps，1 秒）
media/compare/             7 个情绪的三列对比 + all.mp4（Atlas 对比弹层使用）
media/keys/ · media/sheets/ 基础键静帧与联系表
assets/                    三套 GLB 与贴图；来源见 NOTICE.md
docs/                      方法与参考文献
scripts/                   数据、Blender、ffmpeg 与 Pages 组装脚本
```

## 重渲媒体

需要 Blender 5.x、Python 3（Pillow）、ffmpeg。工作台不用重建就能读取新数据/媒体，但 Pages 需要重新部署。

```bash
# facecap（52 键）
blender -b -P scripts/render_facecap.py

# 两套 avatar（72 / 66 键）
blender -b -P scripts/render_avatar.py -- assets/avaturn.glb avaturn
blender -b -P scripts/render_avatar.py -- assets/avatarsdk.glb avatarsdk
python3 scripts/compose.py

# 微动作
blender -b -P scripts/render_move.py -- --glb assets/facecap.glb --tag facecap --slug all
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_move.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_move.py
python3 scripts/build_move_data.py

# Mixamo 动作（需要自备 FBX，放在 local/experiments/mixamo/）
blender -b -P scripts/render_mixamo.py -- --glb assets/avaturn.glb --tag avaturn --slug all
blender -b -P scripts/render_mixamo.py -- --glb assets/avatarsdk.glb --tag avatarsdk --slug all
python3 scripts/compose_mixamo.py
python3 scripts/build_mixamo_data.py

# AU × 微动作（示例一对；整套按 scripts/combo_pairs_data.py 循环）
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
python3 scripts/compose_combo.py
python3 scripts/build_combo_data.py
```

原始帧在 `media/_raw*`，已被 git 忽略。Mixamo 原始 FBX 只在 gitignored 的 `local/experiments/mixamo/`，不随仓库分发。

## 来源

- **CASME II objective classes**：Wang et al. (2017)。7 个 AU 类；36 组组合，33 组可渲。
- **FACS / EMFACS**：Ekman & Friesen。六种原型组合，具体组合随编码手册略有出入。
- **MELAB 简化指南**：中科院心理所页面的 AU→情绪表，作为对照来源，不当真值。
- **ARKit blendshapes**：52 个动作描述，不是情绪。
- **MA-52**：Guo et al. (2024), IEEE TCSVT, arXiv:2403.05234。只借分类学，不转发数据集媒体。
- **MUMIN**：Allwood et al. (2007)。头部与视线标注值。
- **McNeill**：手势类型与相位；用作中性手臂/手指词汇。
- **Mixamo**：Adobe 的动作库。8 个动作下载后重定向；原始 FBX 不随仓库分发。
- **AU × 动作配对**：4 个 FACS 原型与 3 个 MUMIN 风格头/视线动作配对；配对是可视化选择，不是已发表的联合标准。

## 限制

- 三张脸都是合成/虚拟角色，不对应真实人物。
- 预渲染片段固定强度 **0.7**、1 秒放慢，便于观察；真实微表情约 0.1–0.3 强度、0.1–0.5 秒。
- 这是编码可视化，**不是测谎器或诊断工具**。Bond & DePaulo (2006) 的 54% 是常用基线。
- 不包含 CASME II 原始视频，也不二次分发 MA-52 / iMiGUE / SMG 数据集媒体。
- facecap 没有身体和手，只出现在头/视线和 AU × 头/视线组合里。
- 自触、抱臂、坐姿过渡和道具动作需要 IK 或场景，本期不包含；坐姿目前是静态静坐。
- Mixamo 片段是从 4–21 秒原片中取的 3 秒节选，不是无缝循环；页面单次播放，可重播。Hips 位移被忽略，不保留 root motion。
- 模型与媒体许可见 [NOTICE.md](NOTICE.md)，商用前请自行核对。

## 路线

- 把 AU × 微动作扩展到两套 avatar 的手臂和身体动作。
- 自触、抱臂与坐姿过渡：在现有 IK 原型上加对侧上臂目标、肘极向和碰撞体；站起/坐下还要复制 Hips 位移。
- 更多编码和模型，以及 AU 映射/可视化工具。
- 保持数据优先：JSON 进，渲染片段出，工作台直接读两者。

## 如果它有用

如果它帮到了你的教学、研究或虚拟人管线，点个 Star 能帮更多人找到它。欢迎指正和补充更好的来源。

## 许可

- **代码**：MIT，见 [LICENSE](LICENSE)。
- **数据**：CC BY 4.0，见 [DATA-LICENSE.md](DATA-LICENSE.md)。
- **演示媒体**：由本项目渲染并随仓库分发；第三方模型与 Mixamo 动画来源和限制见 [NOTICE.md](NOTICE.md)。
- **Web 依赖**：React、Vite、Tailwind CSS、Radix、Motion、TanStack Query、three.js 等通过 npm 安装，遵循各自许可；构建产物按需包含相应声明。
