<p align="right"><b>English</b> · <a href="README.zh-CN.md">简体中文</a></p>

<img src="docs/images/hero.en.jpg" alt="A cinema app before and after undefault: the home screen and the ticket, with the same content redesigned" width="100%">

# undefault

**An agent skill that takes the AI look out of an interface and keeps everything it says.**

[![Tests](https://github.com/horanzh/undefault/actions/workflows/tests.yml/badge.svg)](https://github.com/horanzh/undefault/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-24292f)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-24292f)](https://agentskills.io)

Hand it a screen that looks like every other generated screen. It redesigns the layout, type, components and graphics, then clicks through the old and new pages to check that no text or control went missing. When you like the result, it writes the decisions down and adds a check that fails when the old habits come back.

It covers websites, phone apps, dashboards and AI products, in web or native code. [What has been tested so far](#what-has-been-tested-and-what-has-not) is listed below.

## Install

```bash
npx skills add horanzh/undefault
```

As a Claude Code plugin:

```text
/plugin marketplace add horanzh/undefault
/plugin install undefault@undefault
```

Or copy [`skills/undefault`](skills/undefault) into your agent's skills folder. For Claude Code that is `~/.claude/skills/`.

Then say what you want in your own words:

> This page looks AI-generated. Fix it.

## Before and after

One sentence each: *"This page reeks of AI, clean it up for me."* Nobody retouched the results.

| Before | After |
|---|---|
| <img src="docs/images/dino-before.jpg" alt="Dinosaur exhibition, before: navy page, pills, a small moon in a circle"> | <img src="docs/images/dino-after.jpg" alt="Dinosaur exhibition, after: a moonlit forest with dinosaurs fills the first screen"> |
| <img src="docs/images/hotpot-before.jpg" alt="Hotpot restaurant, before: dark red gradient and a small pot"> | <img src="docs/images/hotpot-after.jpg" alt="Hotpot restaurant, after: a large copper pot with horns as handles"> |
| <img src="docs/images/adopt-before.jpg" alt="Pet adoption, before: cream page, terracotta buttons, a small framed picture"> | <img src="docs/images/adopt-after.jpg" alt="Pet adoption, after: a street in autumn with the cat and dog walking home"> |
| <img src="docs/images/inn-before.jpg" alt="Seaside inn, before: blurred sunset gradient"> | <img src="docs/images/inn-after.jpg" alt="Seaside inn, after: a sun setting on a drawn sea"> |

Phone apps: a smart home, a trip to Kyoto, and a cinema's seat map and ticket.

**Before**

<img src="docs/images/apps-before.jpg" alt="Four app screens before" width="100%">

**After**

<img src="docs/images/apps-after.jpg" alt="Four app screens after" width="100%">

You can open and click all eleven pairs yourself: clone the repository and open the files in [`examples/`](examples).

## Why it works this way

An interface looks generated when nobody made the choices. The model filled each gap with its most likely answer: the indigo button, three equal cards, the small label above every heading.

**Banning those answers only moves the problem.** Ban purple gradients and models move to cream and terracotta. Ban that and they move to a flat yellow hero. So undefault asks where each choice comes from. Its list of 58 tells is dated, and used to check the work, never to generate it.

**Your content is not the problem.** Most redesigns get tidier by dropping things. Here every fact, field, link and button stays, and nothing is invented. What stands first and which charts matter were decided by people who know the business, so that order stays too. Doubts about the content go in the report, for you to decide.

**Taste gets old.** What counts as current sits in [one file with a date on it](skills/undefault/references/now.md). After 90 days the tools say it is stale. Before drawing, the agent also looks at five to eight recent products of the same kind.

**Clean-up does not last by itself.** The next prompt brings the defaults back, unless the decisions live where your agent reads them and something fails when they are broken.

## What you can ask for

| Say | You get |
|---|---|
| "Why does this look AI?" | **Audit.** A short report with places and reasons. No files change |
| "Make it look less AI", "more modern", "redesign this" | **Remake.** New layout, type and components with the same content |
| "Don't touch the layout, just polish it" | **Clean.** Small visual repairs in place |
| "Align everything", "fix the type hierarchy", "let the UI speak for itself" | **One pass** over the whole screen |
| "Build me a screen for…" | **Build.** Direction first, then the screen |
| "Make our agent stick to one style" | **Lock.** Tokens, a `DESIGN.md` and a gate for CI |

For product screens a Remake chooses one of three styles by how the screen is used, each in light and dark: **Airy** makes an impression, **Calm** steps back for forms and reading, **Console** is for desks that are watched all day. You can also name one.

## How a remake runs

1. **Read.** Your design files, neighbouring screens, and what the brand has already decided. A purple brand keeps its purple.
2. **Look.** It scans the source, takes pictures of the page at several window sizes, and studies current products of the same kind.
3. **Decide.** It writes a five-line brief and the character of the product in values, not moods, with one bold idea that only this product could use.
4. **Draw.** The whole page is planned once and written once.
5. **Compare.** It repeats every click on both pages. Missing text, a lost button, a chart that shrank or weak contrast sends it back.
6. **Report.** What changed, what it left for you to decide, and what it could not check.

## The tools work on their own

Python 3.9 or newer, standard library only. The two that take pictures need Chrome, Chromium or Edge. Run these from `skills/undefault/scripts`.

**`undefault.py scan`** lists tells in your source, each with a fix and a reason to keep it:

```text
$ python3 undefault.py scan src/
Defaults nobody chose
  C3  Gradient text x4
      before.html:139, before.html:139, before.html:484, ...
      fix: Solid ink. Emphasise with size, weight or a line break.
      keep if: A running-state shimmer on live text (an agent working) that stops when the state ends.
```

**`undefault.py census`** counts the values really in use. Seventeen font sizes usually mean there is no system.

**`undefault.py gate`** fails when someone, or some agent, adds a value outside your system:

```text
$ python3 undefault.py gate src/
app.css:10  new literal radius border-radius:13px. Use a radius token.
app.css:10  new raw colour #7c3aed. Use a colour token.

Gate failed: 2 new off-system values.
```

**`compare.py`** checks a redesign against the original:

```text
$ python3 compare.py before.html after.html
== 1920px: 40 controls clicked, 41 states compared
  font sizes: 16 (12 13 13.3 14 15 16 17 18 18.7 20 22 24 26 30 34 72) before, 9 (13 15 17 19 22 26 34 44 60) now
  nothing missing, nothing added, checks pass
```

**`look.py`** takes the pictures. It also measures text that disappears into an image, and says when a page repeats the colours of one it made before.

`look.py` and `compare.py` open HTML files. For SwiftUI, Compose, React Native or Flutter the agent uses a simulator and goes through the same checklist by hand.

## What has been tested, and what has not

- **Twenty pages** went through the Remake: nine websites and eleven phone apps. A separate session wrote each original without knowing what it was for. Another session redesigned it from that one sentence. None are real client pages.
- **Part of the difference is the model.** The originals came from smaller Claude models (Haiku and Sonnet), the redesigns from Claude Opus 5.6. These pages were not redesigned without the skill for comparison.
- **Content held up.** No button or fact was lost. A few hints, legends and repeated labels were dropped or merged.
- **Ten of the twenty were looked at again** by the same session after the tools learned something new. No result was edited by hand.
- **One designer judged them.** The refused pages and the reasons are in [`judged.md`](skills/undefault/references/judged.md), because they teach more than the accepted ones.
- **With and without the skill:** an early version met 18 of 19 criteria, against 14 of 19 without it, and used 37% more tokens. That was three cases, one run each, graded by the skill's own author. It is a hint, not proof.
- **Dense dashboards are the weakest spot.** The rules were rewritten after several refused rounds. The accepted dashboards were drawn by hand, and the skill has not yet repeated that alone.
- **Not tested:** models other than Claude, native code from start to finish, and real phones. All examples are in Chinese, with drawn art instead of photographs.

A first Remake took between 11 and 24 minutes per page in these runs.

## What is inside

```text
skills/undefault/
├── SKILL.md            the method, and what to read for which job
├── references/         tells, styles, mobile, type and motion values, judged pages, sources
├── scripts/            scan, census, gate, compare, look
└── assets/             phone app kit, 90 icons, DESIGN.md template, judged pictures
examples/               eleven before and after pairs
evals/                  four test cases for the skill itself
tests/                  tests for the scripts
```

## Contributing

The most useful things to send are **a tell that has worn out**, **a new default you keep seeing**, and **a page the skill made worse**, with both versions. [CONTRIBUTING.md](CONTRIBUTING.md) says how.

## Credits

undefault builds on ideas from [Anthropic's frontend-design](https://github.com/anthropics/skills), [Impeccable](https://github.com/pbakaus/impeccable), [Taste Skill](https://github.com/Leonxlnx/taste-skill), [Hallmark](https://github.com/Nutlope/hallmark), [Emil Kowalski's skills](https://github.com/emilkowalski/skills), [avoid-ai-design](https://github.com/funboy322/avoid-ai-design), [ds-govern](https://github.com/BIAsia/c2d2c) and others. The rules are written fresh and no code was copied. [`sources.md`](skills/undefault/references/sources.md) says what came from where, and how conflicts between them were settled.

## License

[MIT](LICENSE)
