# Conjectures Figures

用自己的数据绘制可编辑的生物学机制图、证据图和多面板论文图。这个独立的 Agent Skill 从 [Genome Gazing](https://conjectures.claude.com/genome-gazing) 八章和配套论文中提炼版式、配色、字体与证据标注方法。

An independent Agent Skill for editable scientific figures. Includes an SVG template, a Matplotlib example and a searchable source index. No third-party figures or fonts are bundled.

![可编辑模板示例。上方区分观测和推测，下方对比两组比例和独立观测值。所有数值均为模拟数据。](assets/web-layout.svg)

[打开 SVG 模板](assets/web-layout.svg) · [浏览八章索引](references/genome-gazing.md) · [查看制图规则](SKILL.md) · [来源与许可范围](NOTICE.md)

## 在 Codex 中使用

将本仓库克隆到个人技能目录。已经安装同名 Skill 时，先检查现有内容，避免同时加载两份。

```bash
git clone https://github.com/vivarock233-byte/conjectures-figures.git ~/.agents/skills/conjectures-figures
```

也可把仓库放在项目的 `.agents/skills/conjectures-figures/`。保持 `SKILL.md` 与 `assets/`、`references/`、`scripts/` 之间的目录关系。参见 [Codex 官方说明](https://developers.openai.com/codex/skills/)。

在对话中附上数据或草图，说明目标尺寸与要比较的对象。下面是一条可直接使用的请求。

> 用 $conjectures-figures 把我的两组数据画成一张 160 mm 宽的中文 SVG。上方示意两种状态，实线表示观察，虚线表示待验证的关系。下方左图列检出比例和分母，右图显示每个样本的原始值。缺少的数据不要补造。附上图注。

## 选择版式

| 任务 | 从哪里开始 |
|---|---|
| 一个机制加两组证据 | [官网参数](references/web-standard.md)与[主图 24 例](references/theme-style.md) |
| 比例、测量范围、零值、匹配与结构对照 | [证据图选型 16 例](references/evidence-style.md) |
| 正文或补充图排版 | [论文章节](references/chapters.md)、[15 幅图的 130 个面板](references/panels.md)与[排版参数](references/standard.md) |
| 查找具体研究条目 | [270 条中文索引](references/genome-gazing.md)与[图形参数记录](references/atlas.json) |

## 离线查找来源

以下命令在仓库根目录运行。检索工具只需 Python 3.10 或更高版本，默认列出科研图。打开原文链接时才需要联网。

```bash
python3 scripts/atlas.py --id 4
python3 scripts/atlas.py --chapter 2 --role evidence --layout 左右双栏 --limit 5
python3 scripts/atlas.py --keyword 甲基化
python3 scripts/atlas.py --role paper
python3 scripts/atlas.py --verify
```

索引按来源路径计数，共 1,347 项。1,042 个科研图文件包含 270 张主图、766 张证据图和 6 张实验相关图。其余是分享封面、网站设计素材和配套论文图的来源记录。索引中的同图复用与统计口径见[说明](references/web-standard.md)。

## 运行绘图示例

复制 [SVG 模板](assets/web-layout.svg) 可直接编辑矢量对象和文字。绘制论文风格的示例需要 Matplotlib 与 NumPy，建议在虚拟环境中安装。

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 scripts/demo.py --out out
python3 scripts/demo.py --out out --zh
```

每个版本生成 PDF、SVG 和 PNG。中文示例需要本机安装思源黑体、Noto Sans CJK SC 或其他[受支持的中文字体](scripts/figure_style.py)。示例数据有特定的统计口径，使用时请参照[图注](references/example.md)，并替换成自己的数据与说明。

## 许可

原创内容采用 [MIT 许可](LICENSE)。项目与 Anthropic 无隶属关系。外部图片及论文的使用权限请查看[来源声明](NOTICE.md)。
