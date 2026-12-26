<p align="right"><a href="README.md">English</a> · <b>简体中文</b></p>

<img src="docs/images/hero.zh.jpg" alt="同一个购票 App 改版前后：首页和电子票，内容一样，设计重做" width="100%">

# undefault · 去味

**一个给 AI 编程助手用的 Skill：去掉界面里的 AI 味，内容都留着。**

[![Tests](https://github.com/horanzh/undefault/actions/workflows/tests.yml/badge.svg)](https://github.com/horanzh/undefault/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-24292f)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-24292f)](https://agentskills.io)

给它一个一眼就是 AI 做的界面，它会重新设计排版、字体、组件和图形，再把新旧两个页面逐个按钮点一遍，核对有没有丢字、丢按钮。你满意之后，它把这些决定写成规范，再加一道检查：老毛病一回来就报错。

适用于网站、手机 App、后台和 AI 产品，规则覆盖网页代码和原生代码。[目前测过什么](#测过什么没测过什么)写在下面。

## 安装

```bash
npx skills add horanzh/undefault
```

也可以装成 Claude Code 插件：

```text
/plugin marketplace add horanzh/undefault
/plugin install undefault@undefault
```

或者把 [`skills/undefault`](skills/undefault) 整个文件夹复制到你的助手存放 Skill 的地方，Claude Code 是 `~/.claude/skills/`。

装好后，照平时说话的方式说就行：

> 这个页面 AI 味太重了，帮我一键去掉

## 改版前后

每一页都只给了上面那一句话，结果没有人手工修过。

| 原版 | 改后 |
|---|---|
| <img src="docs/images/dino-before.jpg" alt="恐龙特展原版：藏青底、胶囊标签、圆圈里一个小月亮"> | <img src="docs/images/dino-after.jpg" alt="恐龙特展改后：月光下的森林和恐龙铺满首屏"> |
| <img src="docs/images/hotpot-before.jpg" alt="牛肉火锅店原版：暗红渐变和一口小锅"> | <img src="docs/images/hotpot-after.jpg" alt="牛肉火锅店改后：一口大铜锅，牛角做锅耳"> |
| <img src="docs/images/adopt-before.jpg" alt="流浪动物领养原版：米白底、陶土色按钮、一张小插图"> | <img src="docs/images/adopt-after.jpg" alt="流浪动物领养改后：秋天的街道，猫和狗走在回家的路上"> |
| <img src="docs/images/inn-before.jpg" alt="海边民宿原版：模糊的日落渐变"> | <img src="docs/images/inn-after.jpg" alt="海边民宿改后：太阳落在画出来的海面上"> |

手机 App：智能家居、京都行程，以及电影购票的选座和电子票。

**原版**

<img src="docs/images/apps-before.jpg" alt="四个 App 画面，原版" width="100%">

**改后**

<img src="docs/images/apps-after.jpg" alt="四个 App 画面，改后" width="100%">

十一组页面都能自己点开试：把仓库下载下来，打开 [`examples/`](examples) 里的文件。

## 为什么这样做

界面有 AI 味，是因为没有人做过选择。每一处空白，模型都填上最常见的答案：靛蓝色按钮、三张一样的卡片、每个标题上面一行小字。

**只列禁令没有用。** 禁了紫色渐变，模型就换成米白配陶土色；再禁，又换成一整屏亮黄。所以 undefault 问的是每个选择从哪儿来。它也有一份 58 条的特征清单，但清单标着日期，只用来检查，不用来出主意。

**内容没有错。** 很多改版显得清爽，是因为删了东西。这里每条信息、每个字段、链接和按钮都留下，也不编造新的。什么放第一、哪张图表重要，是懂业务的人定的，顺序也照旧。对内容有疑问就写进报告，由你决定。

**审美会过时。** “现在什么样算好看”单独放在[一个标着日期的文件](skills/undefault/references/now.md)里，超过 90 天工具会提醒重新核对。动手之前，它还会先看五到八个同类新产品。

**改完一次管不了多久。** 下一句提示词就会把老毛病带回来，除非这些决定写在 AI 助手读得到的地方，并且有东西在被违反时报错。

## 可以怎么用

| 你说 | 它做 |
|---|---|
| “为什么看着像 AI 做的？” | **走查**：给一份简短报告，写明位置和原因，不改文件 |
| “去 AI 味”“更现代一点”“改版” | **重做**：排版、字体和组件重新设计，内容不变 |
| “布局别动，修一修就好” | **清理**：在原来的位置做小改 |
| “对齐一下”“理一理字体层级”“让内容和 UI 说话” | **单项**：整个画面过一遍 |
| “帮我做一个新页面” | **新建**：先定方向，再动手 |
| “让 AI 以后都按这套风格来” | **锁定**：整理样式变量，写 `DESIGN.md`，加一道自动检查 |

重做产品界面时，它按这个界面怎么用，从三种风格里选一种，每种都有浅色和深色：**轻盈**给人留下印象，**沉静**适合表单和阅读，**控制台**给整天盯着看的工作台。你也可以直接指定。

## 重做一个页面的过程

1. **读。** 先看你的设计规范、相邻页面和品牌已经定下的东西。品牌本来就是紫色，那就留着紫色。
2. **看。** 扫描源码，在几种窗口大小下截图，再看看同类新产品现在怎么做。
3. **定。** 写五行需求，把产品性格写成具体数值，再定一个只有这个产品能用的大胆想法。
4. **做。** 整页一次想完，一次写完。
5. **比。** 在新旧两个页面上点同样的按钮。少了字、丢了按钮、图表变小、文字看不清，都要回去改。
6. **报告。** 改了什么，哪些留给你决定，哪些没法验证。

## 工具可以单独用

需要 Python 3.9 以上，不用装别的库；要截图的两个需要 Chrome、Chromium 或 Edge。在 `skills/undefault/scripts` 目录下运行。

**`undefault.py scan`** 列出源码里的 AI 味特征，每条都写了怎么改、什么情况下可以留：

```text
$ python3 undefault.py scan src/
Defaults nobody chose
  C3  Gradient text x4
      before.html:139, before.html:139, before.html:484, ...
      fix: Solid ink. Emphasise with size, weight or a line break.
      keep if: A running-state shimmer on live text (an agent working) that stops when the state ends.
```

**`undefault.py census`** 数一数实际用了多少种字号、圆角、颜色和阴影。用到十七种字号，通常说明没有规范。

**`undefault.py gate`** 有人（或者 AI）写了规范之外的值，就报错：

```text
$ python3 undefault.py gate src/
app.css:10  new literal radius border-radius:13px. Use a radius token.
app.css:10  new raw colour #7c3aed. Use a colour token.

Gate failed: 2 new off-system values.
```

**`compare.py`** 拿改版和原版逐项核对：

```text
$ python3 compare.py before.html after.html
== 1920px: 40 controls clicked, 41 states compared
  font sizes: 16 (12 13 13.3 14 15 16 17 18 18.7 20 22 24 26 30 34 72) before, 9 (13 15 17 19 22 26 34 44 60) now
  nothing missing, nothing added, checks pass
```

**`look.py`** 负责截图，还会量出哪些字被图片吃掉了；配色和它以前做过的页面太像时，也会提醒。

`look.py` 和 `compare.py` 只能打开 HTML 文件。SwiftUI、Compose、React Native 和 Flutter 要在模拟器里看，由 AI 助手按同一份清单逐条检查。

## 测过什么，没测过什么

- **二十个页面**走完了“重做”：九个网站，十一个手机 App。原版由一个独立会话写，写的时候不知道用途；再由另一个会话按那一句话去改。没有真实客户的页面。
- **差别里有一部分来自模型。** 原版由较小的 Claude 模型（Haiku 和 Sonnet）写，改版由 Claude Opus 5.6 做。这些页面没有再做一份“不装 Skill”的改版来对照。
- **内容保住了。** 没有丢按钮，也没有丢信息；少数操作提示、图例和重复的标签被省掉或合并。
- **其中十页看过不止一次**：工具学到新东西后，同一个会话又回去看了一遍。没有一页是手工修的。
- **评判的是一位设计师。** 被否的页面和原因都写在 [`judged.md`](skills/undefault/references/judged.md) 里，它们比通过的更有用。
- **装与不装的对比：** 早期版本 19 条标准过了 18 条，不装过了 14 条，token 多用 37%。只有三个用例，各跑一次，由 Skill 作者自己打分，只能参考，算不上证明。
- **最弱的是信息密集的后台。** 被否了几轮之后规则重写过。通过的那几张是手工画的，Skill 还没有独立做到同样的水平。
- **没有测过：** Claude 以外的模型、从头到尾用原生代码做的 App、真手机。样例都是中文界面，图是画的，没有用照片。

在这些测试里，第一次重做一页要 11 到 24 分钟。

## 仓库里有什么

```text
skills/undefault/
├── SKILL.md            方法，以及什么任务读哪个文件
├── references/         特征清单、三种风格、手机端、字体和动效数值、好坏对照、来源
├── scripts/            扫描、统计、检查、核对、截图
└── assets/             手机 App 零件、90 个图标、DESIGN.md 模板、对照图
examples/               十一组改版前后的页面
evals/                  四个用来测试 Skill 本身的用例
tests/                  脚本的测试
```

## 参与

最有用的三种反馈：**一条已经过时的特征**、**一个你最近老看到的新套路**、**一个被它越改越差的页面**（请附上前后两版）。做法见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 致谢

undefault 借鉴了 [Anthropic 的 frontend-design](https://github.com/anthropics/skills)、[Impeccable](https://github.com/pbakaus/impeccable)、[Taste Skill](https://github.com/Leonxlnx/taste-skill)、[Hallmark](https://github.com/Nutlope/hallmark)、[Emil Kowalski 的 Skill](https://github.com/emilkowalski/skills)、[avoid-ai-design](https://github.com/funboy322/avoid-ai-design)、[ds-govern](https://github.com/BIAsia/c2d2c) 等项目的想法。规则全部重写，没有复制代码。哪条来自哪里、互相矛盾时怎么取舍，都写在 [`sources.md`](skills/undefault/references/sources.md) 里。

## 许可证

[MIT](LICENSE)
