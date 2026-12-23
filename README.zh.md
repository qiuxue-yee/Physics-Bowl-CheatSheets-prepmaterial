# Physics Bowl Study Guide

给准备 AAPT PhysicsBowl 的学生：两本免费的书，加一份真题索引。[English](README.md)

**[打开网站](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/)**

| [知识手册](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/CheatSheets.pdf) | [精选题](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/SelectedProblems.pdf) |
| :---: | :---: |
| ![手册里讲滑轮的一页，有草图、公式和适用条件](docs/previews/guide.png) | ![题册里的一页解答](docs/previews/problems.png) |

## 有什么用

PhysicsBowl 要在 45 分钟内做 40 道题，内容覆盖高中物理的大部分。AAPT 公开了历年真题，但是按年份排的。想找同一个知识点的十道题，或者查一道错题背后的道理，都不方便。

- **知识手册**逐个讲知识点：先用白话讲道理，需要时配草图，再给公式、适用条件和常见错误。
- **精选题**每个单元十道真题。每道题都链接到书后的解答，也链接到手册里对应的单元。
- **[真题索引](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/questions.html)**把每道真题按单元、知识点和难度分好，点一下就打开官方原卷的那一页。

## 怎么做的

两本书都用 LaTeX 写。一个 Python 脚本把它们一起编译，所以互相之间的页码和链接总是对的。脚本先检查链接和页边距，再写出网站文件。

题目出处记在 [`data/`](data)。[`tests/`](tests) 里的测试会把手册例题的数字重新算一遍，再和印出来的数字比较。

## 数字

| | | 在哪里核对 |
| :--- | ---: | :--- |
| 手册的单元 | 12 | [`guides/physics/units/`](guides/physics/units) |
| 手册的例题 | 89 | [校对记录](REVIEW.md#study-guide-examples) |
| 精选题 | 120 | [`data/problem-sources.json`](data/problem-sources.json) |
| 索引里的真题（2007 到 2026 年） | 950 | [真题索引](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/questions.html) |

## 自己编译

需要 Python 3 和 TeX Live。在仓库根目录运行：

```sh
python -m pip install PyMuPDF
python scripts/build.py --write-docs
python -m unittest discover -s tests
```

各个文件的用途见 [Developer notes](docs/DEVELOPMENT.md)（英文）。

## 已知不足

- 没有物理老师审过这两本书。查了什么、怎么查的，写在[校对记录](REVIEW.md)里（英文）。
- 手册篇幅短，没有讲 inductors、particle physics 和物理学史，而真题有时会考到。
- 没有人测过这两本书能不能提高分数。
- 离线时，两个 PDF 之间的链接只在部分阅读器里能用。

发现错误请[提 issue](https://github.com/qiuxue-yee/Physics-Bowl-CheatSheets-prepmaterial/issues)。

## 版权

这是 Ray Zhou 的独立项目，没有得到 AAPT 的认可。真题和取自真题的图，版权归 AAPT，清单见 [THIRD_PARTY.md](THIRD_PARTY.md)。官方真题和解答见 [AAPT 网站](https://www.aapt.org/Programs/PhysicsBowl/printexams.cfm)。两本书的原创文字用 [CC BY-NC-SA 4.0](LICENSE)，不包括 AAPT 的材料。
