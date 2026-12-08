---
hide:
  - navigation
---

# Scientific Color Maps

**Scientific Color Maps** — расширение QGIS, которое добавляет в менеджер стилей QGIS
[Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) Фабио Крамери, чтобы использовать их
в оформлении любого растрового или векторного слоя.

Scientific colour maps **перцептивно однородны** (равные шаги в данных воспринимаются как равные шаги
цвета), **перцептивно упорядочены**, **читаемы людьми с нарушениями цветового зрения** и **читаемы в
чёрно-белом виде**. В отличие от радужных шкал или jet, они не создают в данных несуществующих
структур и не скрывают существующие.

[Установить](install.md){ .md-button .md-button--primary }
[Работа с расширением](usage/window.md){ .md-button }

![Scientific colour maps, версия 9](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Фабио Крамери, лицензия MIT.*

## Что оно даёт QGIS

Версия 3 расширения содержит **Scientific colour maps 9** (ноябрь 2026 г.):

| Класс | Цветовые карты |
|---|---|
| Последовательные | 21: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| Расходящиеся | 12: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| Многопоследовательные | 3: oleron, bukavu, fes |
| Циклические | 6: batlowO, romaO, bamO, brocO, corkO, vikO |
| Категориальные | 21 палитра различных цветов, названных по последовательным картам с буквой `S`: batlowS, hawaiiS… |

Страница [Выбор цветовой карты](usage/choose.md) объясняет, какой класс подходит для каких данных.

## Основные возможности

- Окно показывает цветовые карты с предпросмотром: отметьте их, чтобы установить в менеджер стилей,
  снимите отметку, чтобы удалить.
- Установленные карты получают тег `Sci.color.maps` и собраны в умной группе
  *Scientific Color Maps v9* менеджера стилей.
- Расширение управляет только картами, которые оно установило: цветовая шкала с тем же именем из
  другого источника никогда не заменяется и не удаляется.
- После обновления карты, цвета которых изменились, помечаются *Доступно обновление* и обновляются
  одним щелчком; карты, которые больше не входят в Scientific colour maps, можно удалить.
- QGIS от 3.40 до 4.x; интерфейс на русском, английском, арабском, греческом, испанском, итальянском,
  китайском, португальском и французском языках.

## Ссылки на цветовые карты

Если вы используете Scientific colour maps в публикации, пожалуйста, сошлитесь на них:

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## Лицензия и авторы

- Расширение: лицензия GNU GPL v2 – Сильвен Тери (Sylvain Théry), CNRS, UMR 5281 ART-Dev.
- Scientific colour maps: лицензия MIT – Copyright © 2026 Fabio Crameri.
- Исходный код: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps), зеркало на
  [GitHub](https://github.com/sylsta/scientific-colour-maps), где можно
  [сообщить о проблеме](https://github.com/sylsta/scientific-colour-maps/issues).
