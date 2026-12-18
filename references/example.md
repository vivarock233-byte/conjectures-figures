# 示例数据与图注

[绘图代码](../scripts/demo.py) 使用固定的公开汇总数据，示范如何把整辑的统计与一个具体问题连接起来。画新图时替换内容、样本、色码绑定和图注。脚本会写入同名的 PDF、PNG 和 SVG 文件，选择新的输出目录以免覆盖旧图。

**图 1　Genome Gazing 中的数据分布与 Ebg 水解证据。** **(a)** 依据 [Yoon 等技术论文](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena) 的研究进程，选取五个统计节点。部分环节略去，数量经原作者约整。**(b–d)** 根据 2026 年 12 月 18 日 [目录](https://conjectures.claude.com/genome-gazing) 的 270 条记录汇总。主题顺序在三图保持一致。矩阵内文字为条目数，色深为该主题内含此标签的比例，多个标签可以共存。散点只标出 18 条正在测试与 4 条获初步实验支持的记录。**(e)** 大肠杆菌基因邻域示意，长度未按比例。虚线表示推测的加工和输入环节，实线表示体外底物转化。**(f)** [第 32 条](https://conjectures.claude.com/genome-gazing/32) 中报告的单次薄层色谱估计区间。矩形表示估计下限与上限，不能解释为置信区间或重复测量的变异度。

分组标签按网站数据类型排列。DNA、RNA 是读段，protein 为蛋白数据库，MS 为质谱，Ribo-seq 为核糖体测序。没有用重复样本补全缺失结果。脚本不依赖在线数据，中文排版需本机有支持汉字的字体。
