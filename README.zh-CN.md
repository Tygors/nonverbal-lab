# 非言语实验室 · Nonverbal Lab

**面部动作单元、微表情与微动作的开源工具和图谱。第一块是 AU 与微表情图谱：52 组组合，来自 CASME II、FACS/EMFACS 和 MELAB 指南，渲染到三张不同的脸上。第二块是头/视线与手臂/手指微动作，第三块是 8 个 Mixamo 动作（7 个站立 + 1 个坐姿）重定向到两套 avatar，第四块把 AU 表情与头/视线动作放在同一条时间轴上。可以浏览、对比、慢放、逐帧，也可以直接复用数据和管线。**

[English](README.md) · **在线：** <https://tygors.github.io/nonverbal-lab/> · **仓库：** <https://github.com/Tygors/nonverbal-lab>

![图谱首页](screenshots/hero.png)

## 仓库里有什么

- **156 段 1 秒片段**：52 组组合 × 3 个模型（`facecap`、`Avaturn`、`AvatarSDK`），24fps，600×734，无烧字标签。
- **45 段微动作片段**：头/视线 11 条 × 3 模型，手臂/手指 6 条 × 2 avatar，1 秒 / 24fps。facecap 没有身体，手臂行显示灰色“无身体”占位。
- **16 段 Mixamo 片段**：思考、挥手、指向、说话、争辩、静立、环顾，以及中性凳子上的坐姿静坐，重定向到 Avaturn / AvatarSDK；30fps，从更长原片中取 3 秒，全身机位，单次播放。
- **36 段 AU × 微动作片段**：4 个 FACS 原型 × 3 个头/视线动作（点头 / 歪头 / 视线回避）× 3 个模型，1 秒 / 24fps；表情 morph 与头/视线骨骼在同一时间轴采样。
- **中英双语交互页**：按情绪/身体部位、来源筛选，三张脸同步对比，0.1–1× 调速，逐帧查看，可复制分享链接。
- **Live 3D**：直接加载三套 GLB，选组合、拖强度滑杆 0–1 实时改 blendshape；Pulse 走一遍 1 秒起落。头/颈/视线滑杆直接转 Mixamo 骨骼（facecap 只有头，眼睛单独转）。
- **数据**：`data/combos.json`（55 条记录，52 条可渲，含中英字段与 AU 键）、`data/au_map.json`、`data/movements.json`（17 条微动作定义、模型支持矩阵与运动通道）、`data/mixamo.json`（8 条动作记录、分组、原片/节选长度）、`data/combo_moves.json`（12 组 AU × 动作记录）。
- **模型**：三个 GLB 和 facecap 贴图都在 `assets/`，可以直接重渲。
- **脚本**：Blender 渲染、ffmpeg 合成、页面生成，以及 Mixamo FBX 重定向。

## 快速开始

页面不需要构建，直接打开 `index.html`，或者起一个本地服务：

```bash
cd nonverbal-lab
python3 scripts/serve.py 8010
# http://localhost:8010/ — 支持 Range，逐帧和拖动时间轴才可用
```

页面默认英文，右上角可切到「中文」，选择会记在本地。**Live 3D 需要通过 HTTP 访问**（上面的本地服务或 GitHub Pages）；浏览器不允许 `file://` 加载 ES 模块。

## 拿到之后能做什么

| | |
|---|---|
| **浏览** | 按高兴、惊讶、悲伤、害怕、生气、厌恶、负性筛选；也可只看 CASME II、FACS 或 MELAB。 |
| **对比** | 同一组 AU、同一强度，三张脸同步播放。 |
| **慢放** | 0.1–1×、±1 帧、统一时间轴。微表情只有 0.1–0.5 秒，这一层是必要的。 |
| **姿态** | 头/颈/视线滑杆直接驱动 avatar 的 Mixamo 骨骼；facecap 只有头，眼睛单独转。 |
| **微动作** | 头/视线三模型、手臂/手指两套 avatar；按身体部位/来源筛选，三列同步播放。 |
| **Mixamo 动作** | 7 个站立动作 + 坐姿静坐重定向到两套 avatar；按手势/说话/基线/坐姿筛选，两列同步播放，可拖 3 秒时间轴。 |
| **AU × 微动作** | 4 个 FACS 原型 × 3 个头/视线动作，三张脸同步；按表情或动作筛选，1 秒循环、逐帧查看。 |
| **复用** | JSON 数据、Blender 脚本、ffmpeg 合成；可以接自己的模型或编码。 |

![Live 3D](screenshots/live.png)

![图谱界面](screenshots/lab.png)

![微动作图谱](screenshots/moves.png)

![Mixamo 动作库](screenshots/mixamo.png)

![AU × 微动作](screenshots/combo.png)

## 目录

```
data/combos.json        55 条组合（52 条可渲），中英字段
data/au_map.json        AU → ARKit 键的映射
data/movements.json     17 条微动作定义、支持矩阵与运动通道
data/mixamo.json        8 条动作记录、分组、原片/节选长度
data/combo_moves.json   12 组 AU × 动作记录、支持矩阵与峰值帧
media/clips/            156 段干净的 1 秒 MP4（600×734），按模型/情绪分目录
media/stills/           峰值帧 WebP，兼作视频封面
media/move/             45 段微动作片段与静帧（头/视线 + 手臂/手指）
media/mixamo/           16 段 Mixamo 片段与静帧（两套 avatar，30fps，3 秒）
media/combo/            36 段 AU × 动作片段与静帧（三模型，24fps，1 秒）
media/compare/          7 个情绪的三列对比 + all.mp4
media/keys/             两套 avatar 的基础键静帧
media/sheets/           基础键表、静帧对比表
scripts/                数据、渲染、合成、建站脚本
assets/                 facecap / Avaturn / AvatarSDK 的 GLB 与贴图（来源见 NOTICE.md）
docs/                   方法与参考文献
index.html              由 scripts/build_site.py 生成
```

## 重新渲染

需要 Blender 5.x、Python 3（Pillow）、ffmpeg。

```bash
# facecap（52 键）
blender -b -P scripts/render_facecap.py

# 两套 avatar（72 / 66 键，键分散在多个网格）
blender -b -P scripts/render_avatar.py -- assets/avaturn.glb avaturn
blender -b -P scripts/render_avatar.py -- assets/avatarsdk.glb avatarsdk

# 加标签、编码 MP4/静帧/对比视频
python3 scripts/compose.py

# 微动作（头/视线三模型，手臂/手指两套 avatar）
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

# AU × 微动作（示例一对；整套见 scripts/combo_pairs_data.py）
blender -b -P scripts/render_move.py -- --glb assets/avaturn.glb --tag avaturn --slug head_nod --combo facs_AU6+12
python3 scripts/compose_combo.py
python3 scripts/build_combo_data.py

# 重建页面
python3 scripts/build_data.py
python3 scripts/build_site.py
```

## 加模型 / 加编码

- **模型**：把带 ARKit/Oculus 命名 blendshape 的 GLB 放进 `assets/`，在 `scripts/render_avatar.py` / `scripts/compose.py` 里登记。键名同时支持 `mouthSmile_L` 和 `mouthSmileLeft`；分散在多个网格的表情键会跨网格同步。
- **编码**：在 `data/combos.json` 增加一条（`source`、`combo`、`noteZh`、`noteEn`），重渲即可。缺键的组合（如 AU38/40 鼻翼）保留为 `rendered:false`。

数据形状：

```json
{
  "emotion": "sadness",
  "source": "casme2",
  "combo": "AU15",
  "slug": "casme2_AU15",
  "auKeys": { "mouthFrown_L": 1.0, "mouthFrown_R": 1.0 },
  "noteZh": "CASME II V 类 · 该组 20 例",
  "noteEn": "CASME II class V · 20 samples in this class",
  "rendered": true
}
```

## 来源

- **CASME II objective classes**：Wang et al., *Objective Classes for Micro-Facial Expression Recognition*（2017）。7 个 AU 类；3 组需要 AU38/40，保留为 `rendered:false`。
- **FACS / EMFACS**：Ekman & Friesen。六种原型组合，具体组合随编码手册略有出入。
- **MELAB 简化指南**：中科院心理所页面的 AU→情绪表，作为对照来源，不当真值。
- **ARKit blendshapes**：52 个动作描述，不是情绪；Apple 文档没有情绪标签。
- **MA-52 微动作**：Guo et al. (2024), IEEE TCSVT, arXiv:2403.05234。7 个身体部位 / 52 个细类；只借分类学，不转发数据集媒体。
- **MUMIN**：Allwood et al. (2007)。头部与视线标注值；本项目的头/视线命名参照它。
- **McNeill**：手势类型与相位（beat/deictic/iconic/metaphoric）；手臂/手指动作用作编码词汇。
- **iMiGUE / SMG**：相关微手势数据集（CVPR 2021；IJCV 2023）；只作背景引用，不转发媒体。
- **Mixamo**：Adobe 的动作库。8 个动作（7 个站立 + 1 个坐姿）下载后重定向到两套 avatar；原始 FBX 不随仓库分发，重定向、凳子和地面、3 秒节选由本项目完成。
- **AU × 动作配对**：4 个 FACS 原型 AU 组与 3 个 MUMIN 风格头/视线动作（点头 / 歪头 / 视线回避）配对；配对是可视化选择，不是已发表的编码标准。

## 限制

- 三张脸都是合成/虚拟角色，不对应真实人物。
- 强度固定 **0.7**、1 秒放慢；真实微表情约 0.1–0.3 强度、0.1–0.5 秒。
- 这是编码可视化，**不是测谎器或诊断工具**。Bond & DePaulo (2006) 的 54% 是常用基线。
- 不包含 CASME II 原始视频，也不二次分发数据集；只复现论文里的 AU 组合。
- 微动作全部由同一批 GLB 自渲；MA-52、iMiGUE、SMG 只引用分类学，不转发数据集视频。
- facecap 没有身体和手，只出现在头/视线行；手臂/手指行为它显示灰色占位。
- 自触（摸鼻、遮脸、抱臂）、坐姿动作和道具动作需要 IK 或场景，本期不包含。
- Mixamo 片段是从 4–21 秒原片中取的 3 秒节选，不是无缝循环；页面单次播放，可手动重播。Hips 位移被忽略，不保留 root motion。
- 坐姿目前是静态坐姿静坐：地面按鞋底对齐，凳子座面放在髋部下方；站起/坐下的过渡需要 Hips 位移，暂未包含。
- 重定向复制骨骼的世界朝向，不做布料或碰撞模拟；原始 Mixamo FBX 不随仓库分发。
- AU × 动作目前只覆盖头/视线；手臂和身体组合是下一步。facecap 没有身体，但支持这些头/视线组合，所以该区块仍是三模型。
- 模型与媒体许可见 [NOTICE.md](NOTICE.md)，商用前请自行核对。

## 路线

- 把 AU × 微动作扩展到两套 avatar 的手臂和身体动作。
- 自触、抱臂与坐姿过渡：在现有 IK 原型上加对侧上臂目标、肘极向和碰撞体；站起/坐下还要复制 Hips 位移。
- 更多编码和模型，以及 AU 映射/可视化工具。
- 保持数据优先：JSON 记录进，片段和可浏览页面出。

## 许可

- **代码**：MIT，见 [LICENSE](LICENSE)。
- **数据**：CC BY 4.0，见 [DATA-LICENSE.md](DATA-LICENSE.md)。
- **演示媒体**：由本项目渲染并随仓库分发；第三方模型与 Mixamo 动画来源和限制见 [NOTICE.md](NOTICE.md)。
