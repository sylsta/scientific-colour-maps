---
hide:
  - navigation
---

# Scientific Color Maps

**Scientific Color Maps** إضافة لبرنامج QGIS تضيف إلى مدير الأنماط في QGIS خرائط الألوان
[Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) التي طورها Fabio Crameri، لاستخدامها
في ترميز أي طبقة نقطية أو متجهية.

خرائط Scientific colour maps **منتظمة إدراكيًا** (الخطوات المتساوية في البيانات تُرى خطوات متساوية
في اللون)، و**مرتبة إدراكيًا**، و**مقروءة لذوي ضعف رؤية الألوان**، و**مقروءة بالأبيض والأسود**.
وخلافًا لخرائط قوس قزح أو jet، فهي لا تُظهر أنماطًا غير موجودة في البيانات ولا تُخفي الموجودة فيها.

[التثبيت](install.md){ .md-button .md-button--primary }
[استخدام الإضافة](usage/window.md){ .md-button }

![خرائط Scientific colour maps، الإصدار 9](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Fabio Crameri، رخصة MIT.*

## ما تضيفه إلى QGIS

يتضمن الإصدار 3 من الإضافة **Scientific colour maps 9** (نوفمبر 2026):

| الفئة | خرائط الألوان |
|---|---|
| متتابعة | 21: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| متباعدة | 12: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| متعددة التتابع | 3: oleron, bukavu, fes |
| دورية | 6: batlowO, romaO, bamO, brocO, corkO, vikO |
| فئوية | 21 لوحة من ألوان متمايزة، تحمل أسماء الخرائط المتتابعة مع حرف `S`: batlowS، hawaiiS… |

تشرح صفحة [اختيار خريطة ألوان](usage/choose.md) أي فئة تناسب أي بيانات.

## الوظائف الرئيسية

- نافذة تعرض خرائط الألوان مع معاينة: حدّدها لتثبيتها في مدير الأنماط، وألغِ تحديدها لإزالتها.
- تحمل الخرائط المثبتة الوسم `Sci.color.maps` وتُجمع في المجموعة الذكية *Scientific Color Maps v9*
  في مدير الأنماط.
- لا تدير الإضافة إلا الخرائط التي ثبّتتها: تدرج ألوان بالاسم نفسه من مصدر آخر لا يُستبدل ولا يُزال
  أبدًا.
- بعد الترقية، تُعلَّم الخرائط التي تغيرت ألوانها بـ *تحديث متاح* وتُحدَّث بنقرة واحدة؛ ويمكن إزالة
  الخرائط التي لم تعد جزءًا من Scientific colour maps.
- QGIS من 3.40 إلى 4.x؛ الواجهة بالعربية والإنجليزية والإسبانية والإيطالية والبرتغالية والروسية
  والصينية والفرنسية واليونانية.

## الاستشهاد بخرائط الألوان

إذا استخدمت Scientific colour maps في منشور، يُرجى الاستشهاد بها:

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## الرخصة والمساهمون

- الإضافة: رخصة GNU GPL v2 – Sylvain Théry، CNRS، UMR 5281 ART-Dev.
- خرائط Scientific colour maps: رخصة MIT – Copyright © 2026 Fabio Crameri.
- الشيفرة المصدرية: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps)، مع نسخة
  مطابقة على [GitHub](https://github.com/sylsta/scientific-colour-maps)، حيث يمكن
  [الإبلاغ عن المشكلات](https://github.com/sylsta/scientific-colour-maps/issues).
