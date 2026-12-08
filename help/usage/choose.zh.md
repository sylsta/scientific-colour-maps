# 选择颜色映射

颜色映射的类别取决于数据的性质。所有 Scientific colour maps 都是感知均匀的，并且色觉障碍人士可读：在同一类别中，选择您喜欢的即可。

## 顺序：从低值到高值

![batlow](../assets/batlow.svg){ width=300 }

适用于从低值到高值、中间没有特殊值的数据：高程、密度、温度、浓度… *batlow* 是很好的默认选择。*batlowW* 和 *batlowK* 分别以白色和黑色结束；*grayC* 是灰度。

顺序：batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo。

## 发散：围绕中心值

![vik](../assets/vik.svg){ width=300 }

适用于具有有意义的中心值（零、平均值、阈值）并向两侧偏离的数据：异常、差值、增减。将颜色映射的中心设在该值上（例如使用对称的最小值和最大值）。

发散：broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston。

## 多段顺序：两个域

![oleron](../assets/oleron.svg){ width=300 }

两个并列的顺序颜色映射，中间有明显的转折：适用于分为两个域的数据，例如海平面上下的地形和水深。将颜色映射的断点设在分隔两个域的值上。

多段顺序：oleron, bukavu, fes。

## 循环：周期性数据

![romaO](../assets/romaO.svg){ width=300 }

两端颜色相同：适用于循环往复的数据，例如方向、角度、相位、一天中的时间或一年中的月份。

循环：batlowO, romaO, bamO, brocO, corkO, vikO。

## 分类：类别

![batlowS](../assets/batlowS.svg){ width=300 }

由不同颜色组成的调色板，适用于无顺序的分类数据：土地利用、地质单元、类别。矢量图层使用*分类*渲染器，栅格图层使用*调色板/唯一值*。

插件将它们安装为离散色带：每个类别取调色板中的一种颜色，而不是两种颜色的混合。

分类：名称以 `S` 结尾的 21 个调色板（batlowS、hawaiiS、tokyoS…）。

## 更多信息

[Scientific colour maps 网站](https://www.fabiocrameri.ch/colourmaps/)提供了更多建议，Crameri、Shephard 和 Heron（2020）的文章
[The misuse of colour in science communication](https://doi.org/10.1038/s41467-020-19160-7)
解释了为什么一些常见的颜色映射会扭曲数据。
