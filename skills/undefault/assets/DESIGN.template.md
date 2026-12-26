---
version: alpha
name: "<product>"
description: "<what it is, for whom, in one sentence>"
colors:
  ground: "<#hex>"
  surface: "<#hex>"
  ink: "<#hex>"
  ink-muted: "<#hex>"
  line: "<#hex>"
  accent: "<#hex>"
  on-accent: "<#hex>"
  danger: "<#hex>"
typography:
  body:
    fontFamily: "<Latin>, PingFang SC, Noto Sans SC, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "<same family>"
    fontSize: 13px
    fontWeight: 500
    lineHeight: 1.4
  title:
    fontFamily: "<display or same family>"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.25
rounded:
  control: 6px
  card: 10px
  overlay: 14px
spacing:
  inline: 8px
  related: 16px
  inset: 24px
  group: 40px
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.control}"
    padding: 10px 16px
---

# <Product> design

<!-- Replace every line in angle brackets. The numbers above are placeholders, not advice. Delete what does not apply. Tokens in code live in <path>; if the two disagree, code wins and this file gets fixed. -->

## Overview

<Three sentences. What people come here to do, what the interface should be remembered for, and what it must never feel like.>

**Surface:** <persuade / operate / both, with paths>

## Colors

| Token | Job | Because |
|---|---|---|
| accent | <the one thing it marks> | <where it comes from> |

Dark theme: <own values, or "not supported">.

## Typography

<Which face does what, where it is loaded from, its licence. Chinese stack and line-height if Chinese is shown.>

## Layout

<Page margin, widths, grid, what happens at 375.>

## Elevation & Depth

<What may float. Everything else uses a line or a surface step.>

## Shapes

<Radius by nesting. One hairline value: <value>.>

## Components

<One card per component that has drifted at least once.>

### <Name>
- When:
- Do:
- Not:
- Instead:
- Because:
- States: <default, hover, focus, active, disabled, busy, error>
- Wording:
- Check:

## Do's and Don'ts

- Do <…>. Don't <…>; <use this instead>.

## Kept on purpose

<Choices that look like defaults but were decided. Mirror them under `allow` in .undefault.json.>

- <Tell ID>: <reason, who decided, date>

## Changing this system

New token: propose it here with the screen that needs it. Approved by: <name>. Next review: <date>.
