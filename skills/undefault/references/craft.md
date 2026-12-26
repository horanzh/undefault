# Craft values

Starting values that work together. A project's own tokens win. Change them for a reason and then use the new value everywhere: consistency matters more than any single number here.

## Type

- Five to seven fixed sizes in the whole product, four or five on one screen. How to order them is in `passes.md`. Marketing pages add one or two display sizes.
- Body copy 65 to 75 characters wide at line-height 1.5 to 1.6. Headings 1.05 to 1.25, tighter as they grow.
- Two or three weights. Build hierarchy with size and colour first.
- `text-wrap: balance` on headings, `pretty` on paragraphs. Read the actual breaks at both widths.
- `tabular-nums` for anything that updates or lines up in columns.
- Load only the weights you use, with a fallback of similar metrics.

### Chinese and mixed script

- Stack: Latin family, then CJK by name, then generic: `"Your Latin", "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif`.
- Body line-height 1.6 to 1.75, headings 1.2 to 1.35. Lines of about 28 to 38 characters.
- No synthetic italic and no negative tracking. Emphasise with weight or colour.
- Curly quotes share code points with Latin, so a Latin-first stack draws them thin and half width inside Chinese. Use 「」, or give quotes a CJK face with `unicode-range`.
- Full-width punctuation in Chinese sentences; a small gap between Chinese and Latin or digits. Follow the project's habit for whether that gap is typed.
- Break headlines by meaning, never inside a word. Check widows of one or two characters.
- Chinese labels are shorter than English and sit visually larger. Test both languages in the same component.

## Space

- A 4px grid. Fine control padding may use 2 and 6.
- Give distances roles rather than picking numbers: page margin 32, between groups 40, between related cards 16, inside a card 24, sidebar 240.
- Space inside a group is clearly smaller than space around it. If you need a line to show grouping, try the space first.
- Check that the headline, the sections and the footer share one left edge at both widths. A `padding` shorthand on one section is the usual culprit.
- Align by eye after aligning by number: icons beside text, play triangles and quotation marks usually need a pixel or two.

## Radius and edges

- Nested corners: `inner = max(0, outer − inset)`, where inset is padding plus border. When the result is below about 2px, use a square corner.
- Squircle: `corner-shape: superellipse(1.5)` with the radius multiplied by 1.25, behind `@supports`; plain radius otherwise.
- One hairline value in the whole product. 0.5px looks finer; 1px is the safe choice if many users have 1x displays. Check on one.
- Either a border or a shadow marks an edge. Shadow means that something floats: menus, dialogs, drags.
- Images get a faint inset outline so pale photos keep their edge.

## Colour

- Name by job (`--ground`, `--ink`, `--ink-muted`, `--line`, `--accent`, `--danger`), not by hue.
- Build ramps in OKLCH for even steps. Dark mode is its own palette: raised surfaces get lighter, accents lose some chroma, shadows nearly vanish.
- Text 4.5:1, large text and control edges 3:1, in every theme and on every surface step. Check placeholder and disabled text by eye as well.
- State is never colour alone.
- Set link colour everywhere, navigation included. Browser blue is a default nobody chose.
- Pure black, pure white and tinted neutrals are all fine once chosen.

## States

- Layer them. Selected changes the fill; hover and press add a translucent layer on top, so hovering a selected row still shows.
- Focus: 2px, at least 3:1 against its surroundings, offset so it does not touch text. A 1px quiet ring usually fails this; measure before using one.
- Targets at least 24px, 44px on touch. Extend the hit area without growing the drawing. Mobile inputs at 16px or more, or iOS zooms.
- Hover styles behind `@media (hover: hover)`.

## Motion

Ask first how often someone sees it. Something used a hundred times a day should not animate.

| Moment | Duration |
|---|---|
| Press | 100 to 160ms, `scale(0.97)` |
| Tooltip, small popover | 125 to 200ms |
| Dropdown, select | 150 to 250ms |
| Dialog, drawer | 200 to 500ms |

- Ease out: `cubic-bezier(0.23, 1, 0.32, 1)`. Avoid ease-in for things entering; it feels late.
- Exit faster than enter. Enter from about `scale(0.95)` with opacity, never from 0. Grow popovers from their trigger with `transform-origin`.
- Animate transform and opacity. Name the properties.
- Transitions must be interruptible: use CSS transitions rather than keyframes for anything a user can reverse.
- Content never waits for an animation to be readable. Do not fade in the first view or list rows from opacity 0: in a tab that opened in the background the fade stops halfway and the text stays grey. Slide a new row in at full opacity.
- Under `prefers-reduced-motion`, drop movement and keep a short fade.
- A running shimmer or spinner stops the moment the state ends.

## Content

- Sample data comes from one invented scenario, labelled as sample, with uneven values (1,238 and +1.83%), long and short names, and different dates.
- Numbers carry units and a period. "12%" of what, since when?
- Icons come from one set at one stroke weight and optical size. Text alone is often clearer.
- Set title, description, favicon and share image. Nobody chooses the starter's.
