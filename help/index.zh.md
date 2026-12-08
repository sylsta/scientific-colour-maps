---
hide:
  - navigation
---

# Scientific Color Maps

**Scientific Color Maps** 是一个 QGIS 插件，它将 Fabio Crameri 的
[Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) 添加到 QGIS 样式管理器中，以便在任何栅格或矢量图层的符号化中使用。

Scientific colour maps **感知均匀**（数据中相等的步长被看作相等的颜色步长）、**感知有序**、**色觉障碍人士可读**，并且**黑白打印也可读**。与彩虹或 jet 色带不同，它们不会制造数据中不存在的特征，也不会掩盖数据中存在的特征。

[安装](install.md){ .md-button .md-button--primary }
[使用插件](usage/window.md){ .md-button }

![Scientific colour maps 第 9 版](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Fabio Crameri，MIT 许可证。*

## 它为 QGIS 带来什么

插件第 3 版包含 **Scientific colour maps 9**（2026 年 11 月）：

| 类别 | 颜色映射 |
|---|---|
| 顺序 | 21 个：batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| 发散 | 12 个：broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| 多段顺序 | 3 个：oleron, bukavu, fes |
| 循环 | 6 个：batlowO, romaO, bamO, brocO, corkO, vikO |
| 分类 | 21 个由不同颜色组成的调色板，以顺序颜色映射的名称加 `S` 命名：batlowS、hawaiiS… |

[选择颜色映射](usage/choose.md)说明了哪一类适合哪种数据。

## 主要功能

- 一个窗口列出颜色映射及其预览：勾选即可安装到样式管理器，取消勾选即可移除。
- 已安装的颜色映射带有标签 `Sci.color.maps`，并汇集在样式管理器的智能组 *Scientific Color Maps v9* 中。
- 插件只管理它自己安装的颜色映射：来自其他来源的同名颜色渐变永远不会被替换或移除。
- 升级后，颜色发生变化的映射会标记为*有可用更新*，一键即可更新；已不属于 Scientific colour maps 的映射可以移除。
- 支持 QGIS 3.40 至 4.x；界面语言包括中文、英语、阿拉伯语、法语、希腊语、意大利语、葡萄牙语、俄语和西班牙语。

## 引用颜色映射

如果您在出版物中使用 Scientific colour maps，请引用：

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## 许可证与致谢

- 插件：GNU GPL v2 许可证 – Sylvain Théry，CNRS，UMR 5281 ART-Dev。
- Scientific colour maps：MIT 许可证 – Copyright © 2026 Fabio Crameri。
- 源代码：[GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps)，镜像于
  [GitHub](https://github.com/sylsta/scientific-colour-maps)，可在那里[报告问题](https://github.com/sylsta/scientific-colour-maps/issues)。
