# 安装

## 要求

QGIS **3.40** 或更高版本，包括 **QGIS 4**。插件不需要其他任何东西。

## 从 QGIS 插件库安装（推荐）

1. 在 QGIS 中，打开*插件 → 管理和安装插件…*
2. 在*全部*中搜索 **Scientific Color Maps**。
3. 点击*安装插件*。

插件会添加：

- *插件 → Scientific Color Maps V9* 菜单，包含*浏览 XML 颜色映射*（插件窗口）、*设置*和*帮助*；
- 一个工具栏，其中有一个打开插件窗口的按钮；
- *设置 → 选项…* 中的 *Scientific Color Maps V9* 页面。

## 从 zip 文件安装

每个版本的 zip 都附在 [GitHub 上的发布版本](https://github.com/sylsta/scientific-colour-maps/releases)中。在 QGIS 中打开*插件 → 管理和安装插件… → 从 ZIP 安装*，选择 zip，然后点击*安装插件*。

## 从第 2 版（Scientific colour maps 8）升级

用早期版本安装的颜色映射会保留在样式管理器中，使用它们的图层也不会改变。升级后打开插件窗口时：

- 颜色在第 9 版中发生变化的映射会标记为**有可用更新**：*更新 N 个调色板*按钮会用新颜色替换它们（参见[插件窗口](usage/window.md)）；
- 已从 Scientific colour maps 中移除的 **naviaW** 和 **naviaWS** 会列在**不再包含于第 9 版**下：取消勾选并应用即可移除；
- 样式管理器中的智能组 *Scientific Color Maps v8* 会被 *Scientific Color Maps v9* 取代。

## 卸载

卸载前，您可以打开插件窗口，点击*全不选*，然后点击*应用更改*，从样式管理器中移除已安装的颜色映射。卸载插件（*插件 → 管理和安装插件… → 已安装 → 卸载插件*）不会移除它们：它们仍可作为普通颜色渐变使用。
