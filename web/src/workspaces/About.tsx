import * as Tabs from '@radix-ui/react-tabs'
import { ArrowUpRight, BookOpen, ShieldCheck } from 'lucide-react'
import type { ReactNode } from 'react'
import { useI18n } from '@/i18n/I18nProvider'
import { media } from '@/data/media'
import type { Catalog } from '@/data/schemas'
import { Badge } from '@/components/ui/Badge'
import { cn } from '@/lib/utils'
import { GithubMark } from '@/shell/GithubMark'

const repo = 'https://github.com/Tygors/nonverbal-lab'
const docs = (path: string) => `${repo}/blob/main/${path}`

const copy = {
  en: {
    tabs: ['Overview', 'Method', 'Research', 'Run', 'License'],
    method: [
      {
        title: 'Facial atlas',
        body: 'Fifty-two AU combinations from CASME II classes, FACS/EMFACS prototypes and the MELAB guide. Each is rendered at intensity 0.7 over 24 frames at 24 fps, with neutral, rise, hold and fall phases. Facecap has 52 ARKit-style keys; Avaturn and AvatarSDK use camelCase keys spread across several meshes.',
      },
      {
        title: 'Micro-movements',
        body: 'Head/gaze and arm/hand actions are defined as semantic channels and applied to bones. Elbow, wrist and finger hinges use bone-local axes so the joints do not hyperextend. facecap has no body, so arm/hand rows show a disabled tile.',
      },
      {
        title: 'Mixamo library',
        body: 'Eight Mixamo actions, including a seated idle, are retargeted by copying world-space bone orientations onto both avatars. Clips are 3-second excerpts at 30 fps. The seated set adds a procedural stool and floor; raw Mixamo FBX files stay out of the repository.',
      },
      {
        title: 'AU × movement',
        body: 'Four FACS prototypes are paired with nod, tilt and gaze aversion. Facial morphs and head/gaze bones are sampled on the same one-second timeline. The pairing is a visualisation choice, not a joint coding standard.',
      },
      {
        title: 'Live 3D',
        body: 'The browser loads a GLB, writes morph weights directly, and rotates the Mixamo head, neck and eye bones. Intensity is continuous from 0–1; the pre-rendered clips use a fixed 0.7 for readability.',
      },
    ],
    research: [
      ['CASME II objective classes', 'Wang et al. (2017). Seven AU-based classes; the source of 36 combinations. No video data is redistributed.'],
      ['FACS / EMFACS', 'Ekman & Friesen. Prototype AU combinations; exact sets vary by coding manual.'],
      ['MELAB guide', 'A simplified AU → emotion table, kept as a comparison source rather than ground truth.'],
      ['MA-52', 'Guo et al. (2024). Seven body-level and 52 action-level labels; only the taxonomy is borrowed, no dataset media.'],
      ['MUMIN', 'Allwood et al. (2007). Head and gaze coding values used for the head/gaze vocabulary.'],
      ['McNeill', 'Gesture types and phases used as a neutral arm/hand vocabulary.'],
    ],
    run: [
      ['Preview the workbench', 'npm install && npm run dev', 'web/'],
      ['Build the site', 'npm run build:site', 'web/ — writes the Vite app and assembles data/media/assets'],
      ['Re-render AU clips', 'blender -b -P scripts/render_facecap.py', 'repository root'],
      ['Rebuild data', 'python3 scripts/build_data.py', 'repository root'],
    ],
    license: [
      ['Code', 'MIT. See LICENSE.'],
      ['Data', 'CC BY 4.0. See DATA-LICENSE.md; attribution to the coding sources is required.'],
      ['Demo media', 'Rendered by this project and distributed with the repository.'],
      ['Third-party models and Mixamo', 'Provenance and restrictions are in NOTICE.md. Raw Mixamo FBX and dataset videos are not redistributed.'],
    ],
    links: [
      ['Method notes', docs('docs/method.md')],
      ['References', docs('docs/research.md')],
      ['Third-party notice', docs('NOTICE.md')],
      ['Data license', docs('DATA-LICENSE.md')],
    ],
  },
  zh: {
    tabs: ['概览', '方法', '研究来源', '运行', '许可'],
    method: [
      {
        title: '面部图谱',
        body: '52 组 AU 组合来自 CASME II 类别、FACS/EMFACS 原型与 MELAB 指南。全部以 0.7 强度渲染 24 帧 / 24fps，包含中性、上升、保持、回落四段。facecap 用 52 个 ARKit 风格键；Avaturn / AvatarSDK 用 camelCase 键，分散在多个网格。',
      },
      {
        title: '微动作',
        body: '头/视线与手臂/手指动作先用语义通道定义，再写入骨骼。肘、腕、手指使用骨骼局部铰链轴，避免反关节。facecap 没有身体，手臂/手指行显示灰色占位。',
      },
      {
        title: 'Mixamo 动作库',
        body: '8 个 Mixamo 动作（含坐姿）通过复制世界朝向重定向到两套 avatar；30fps，取 3 秒节选。坐姿额外生成中性凳子和地面；原始 Mixamo FBX 不入库。',
      },
      {
        title: 'AU × 微动作',
        body: '4 个 FACS 原型与点头、歪头、视线回避配对；表情 morph 与头/视线骨骼在同一 1 秒时间轴采样。配对是可视化选择，不是联合编码标准。',
      },
      {
        title: '实时 3D',
        body: '浏览器直接加载 GLB、写入 morph 权重，并旋转 Mixamo 头/颈/眼骨。强度 0–1 连续可调；预渲染片段固定 0.7 是为了可读性。',
      },
    ],
    research: [
      ['CASME II objective classes', 'Wang et al. (2017)。7 个 AU 类；36 组组合的来源。不转发视频数据。'],
      ['FACS / EMFACS', 'Ekman & Friesen。原型 AU 组合；具体组合随编码手册略有出入。'],
      ['MELAB 指南', '简化的 AU → 情绪表，作为对照来源，不当真值。'],
      ['MA-52', 'Guo et al. (2024)。7 个身体部位 / 52 个细类；只借分类学，不转发数据集媒体。'],
      ['MUMIN', 'Allwood et al. (2007)。头部与视线标注值，用于头/视线命名。'],
      ['McNeill', '手势类型与相位，用作中性手臂/手指词汇。'],
    ],
    run: [
      ['预览工作台', 'npm install && npm run dev', 'web/'],
      ['构建站点', 'npm run build:site', 'web/ — 构建 Vite 应用并组装 data/media/assets'],
      ['重渲 AU 片段', 'blender -b -P scripts/render_facecap.py', '仓库根目录'],
      ['重建数据', 'python3 scripts/build_data.py', '仓库根目录'],
    ],
    license: [
      ['代码', 'MIT，见 LICENSE。'],
      ['数据', 'CC BY 4.0，见 DATA-LICENSE.md；需署名编码来源。'],
      ['演示媒体', '由本项目渲染，随仓库分发。'],
      ['第三方模型与 Mixamo', '来源和限制见 NOTICE.md；原始 Mixamo FBX 与数据集视频不转发。'],
    ],
    links: [
      ['方法说明', docs('docs/method.md')],
      ['参考文献', docs('docs/research.md')],
      ['第三方声明', docs('NOTICE.md')],
      ['数据许可', docs('DATA-LICENSE.md')],
    ],
  },
} as const

export function AboutWorkspace({ catalog }: { catalog?: Catalog }) {
  const { t, lang } = useI18n()
  const c = copy[lang]
  const stats = [
    { value: catalog?.combos.combos.filter((item) => item.rendered).length ?? 52, label: t('statsCombos') },
    { value: catalog?.movements.items.filter((item) => item.show).length ?? 17, label: t('statsMoves') },
    { value: catalog?.mixamo.items.filter((item) => item.show).length ?? 8, label: t('statsMixamo') },
    { value: catalog?.combosMoves.items.filter((item) => item.show).length ?? 12, label: t('statsCombosMoves') },
  ]

  return (
    <div className="mx-auto h-full w-full max-w-[1120px] overflow-y-auto px-4 pb-24 pt-6 sm:px-6 lg:pb-12">
      <section className="panel relative overflow-hidden p-5 sm:p-7">
        <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(600px_280px_at_85%_-10%,rgba(124,155,255,.16),transparent_70%)]" />
        <div className="relative grid gap-6 lg:grid-cols-[1.15fr_.85fr] lg:items-center">
          <div>
            <p className="mono text-[10px] uppercase tracking-[0.18em] text-dim-2">{t('aboutKicker')}</p>
            <h1 className="mt-2 text-[30px] font-semibold tracking-tight text-fg sm:text-[38px]">{t('aboutTitle')}</h1>
            <p className="mt-2 max-w-[620px] text-[12px] leading-relaxed text-dim">{t('aboutSub')}</p>
            <div className="mt-4 flex flex-wrap gap-2">
              <a
                href={repo}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex h-8 items-center gap-2 rounded-xl bg-accent px-3 text-[11px] font-medium text-[#07080b] shadow-[0_8px_24px_rgba(124,155,255,.18)]"
              >
                <GithubMark size={13} /> {t('aboutRepo')}
              </a>
              <a
                href={docs('docs/method.md')}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex h-8 items-center gap-2 rounded-xl border border-line-2 px-3 text-[11px] font-medium text-fg hover:bg-white/[.04]"
              >
                <BookOpen size={13} /> {t('aboutDocs')}
              </a>
            </div>
          </div>
          <div className="grid grid-cols-3 gap-1.5 overflow-hidden rounded-xl border border-line bg-black/30">
            {[
              ['facecap', 'facecap'],
              ['avaturn', 'Avaturn'],
              ['avatarsdk', 'AvatarSDK'],
            ].map(([key, label]) => (
              <div key={key} className="relative">
                <img
                  src={media.atlasStill(key, 'happiness', 'casme2_AU6+12')}
                  alt={label}
                  className="aspect-[600/734] w-full object-cover opacity-85"
                  loading="lazy"
                />
                <span className="mono absolute bottom-1.5 left-1.5 rounded bg-black/60 px-1.5 py-0.5 text-[8px] text-white/80">
                  {label}
                </span>
              </div>
            ))}
          </div>
        </div>
        <div className="relative mt-6 grid grid-cols-2 gap-2 sm:grid-cols-4">
          {stats.map((stat) => (
            <div key={stat.label} className="rounded-xl border border-line bg-black/20 px-3 py-2.5">
              <p className="mono text-[19px] text-fg">{stat.value}</p>
              <p className="text-[9px] uppercase tracking-wide text-dim-2">{stat.label}</p>
            </div>
          ))}
        </div>
      </section>

      <Tabs.Root defaultValue="overview" className="mt-4">
        <Tabs.List className="no-scrollbar flex gap-1 overflow-x-auto rounded-xl border border-line bg-panel/50 p-1">
          {c.tabs.map((label, index) => {
            const value = ['overview', 'method', 'research', 'run', 'license'][index]
            return (
              <Tabs.Trigger
                key={value}
                value={value}
                className="rounded-lg px-3 py-1.5 text-[11px] text-dim transition-colors data-[state=active]:bg-white/[.07] data-[state=active]:text-fg"
              >
                {label}
              </Tabs.Trigger>
            )
          })}
        </Tabs.List>

        <Tabs.Content value="overview" className="mt-4 grid gap-3 md:grid-cols-2">
          <InfoCard title={t('aboutClaimTitle')} body={t('aboutClaim')} icon={<ShieldCheck size={14} />} />
          <InfoCard title={t('aboutFacesTitle')} body={`${t('aboutFaces')} ${t('aboutIntensity')}`} />
          <InfoCard title={t('aboutBondTitle')} body={t('aboutBond')} />
          <div className="panel p-4">
            <p className="text-[10px] uppercase tracking-[0.14em] text-dim-2">{t('aboutLicenseTitle')}</p>
            <p className="mt-2 text-[11px] leading-relaxed text-[#aab4c4]">
              {t('aboutCode')} · {t('aboutData')} · {t('aboutMedia')}
            </p>
            <p className="mt-2 text-[10px] leading-relaxed text-dim">{t('aboutNotice')}</p>
            <div className="mt-3 flex flex-wrap gap-2">
              {c.links.map(([label, href]) => (
                <a
                  key={href}
                  href={href}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1 text-[10px] text-accent-2 underline-offset-2 hover:underline"
                >
                  {label} <ArrowUpRight size={10} />
                </a>
              ))}
            </div>
          </div>
        </Tabs.Content>

        <Tabs.Content value="method" className="mt-4 grid gap-3 md:grid-cols-2">
          {c.method.map((item) => (
            <InfoCard key={item.title} title={item.title} body={item.body} />
          ))}
        </Tabs.Content>

        <Tabs.Content value="research" className="mt-4 grid gap-3 md:grid-cols-2">
          {c.research.map(([title, body]) => (
            <InfoCard key={title} title={title} body={body} />
          ))}
        </Tabs.Content>

        <Tabs.Content value="run" className="mt-4">
          <div className="panel p-4">
            <p className="text-[11px] leading-relaxed text-[#aab4c4]">{t('aboutRunBody')}</p>
            <div className="mt-3 grid gap-2">
              {c.run.map(([label, command, where]) => (
                <div key={label} className="rounded-xl border border-line bg-black/25 p-3">
                  <div className="flex items-center justify-between gap-3">
                    <span className="text-[11px] font-medium text-fg">{label}</span>
                    <Badge tone="neutral">{where}</Badge>
                  </div>
                  <pre className="mono mt-2 overflow-x-auto text-[10px] leading-relaxed text-[#b7c2d6]">
                    <code>{command}</code>
                  </pre>
                </div>
              ))}
            </div>
          </div>
        </Tabs.Content>

        <Tabs.Content value="license" className="mt-4 grid gap-3 md:grid-cols-2">
          {c.license.map(([title, body]) => (
            <InfoCard key={title} title={title} body={body} />
          ))}
          <div className="panel p-4 md:col-span-2">
            <p className="text-[10px] uppercase tracking-[0.14em] text-dim-2">{t('aboutResearchTitle')}</p>
            <p className="mt-2 text-[11px] leading-relaxed text-[#aab4c4]">{t('aboutResearchBody')}</p>
          </div>
        </Tabs.Content>
      </Tabs.Root>

      <footer className="mt-6 flex flex-wrap items-center justify-between gap-3 border-t border-line pt-4 text-[10px] text-dim-2">
        <span>{t('footerNote')}</span>
        <div className="flex items-center gap-3">
          <a className="inline-flex items-center gap-1 hover:text-fg" href={repo} target="_blank" rel="noopener noreferrer">
            <GithubMark size={11} /> GitHub
          </a>
          <a className="inline-flex items-center gap-1 hover:text-fg" href="https://tygors.github.io/nonverbal-lab/" target="_blank" rel="noopener noreferrer">
            GitHub Pages <ArrowUpRight size={10} />
          </a>
        </div>
      </footer>
    </div>
  )
}

function InfoCard({ title, body, icon }: { title: string; body: string; icon?: ReactNode }) {
  return (
    <div className={cn('panel p-4')}>
      <p className="flex items-center gap-1.5 text-[11px] font-medium text-fg">
        {icon} {title}
      </p>
      <p className="mt-2 text-[11px] leading-relaxed text-[#aab4c4]">{body}</p>
    </div>
  )
}
