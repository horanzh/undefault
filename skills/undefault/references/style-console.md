# Style: Console

For screens that stay open all day: figures, charts and lists side by side. Read `modern.md` first; this file only holds the look.

**Use it when** people watch and act on the same screen: support and operations desks, ad and sales dashboards, monitoring, approvals, agent runs.
**Not for** occasional use, reading or forms. Every style comes in light and dark; the client's own mode is the one you design first and show first.

Three earlier versions were rejected: thin panes edge to edge; a giant "next item" with a wall of cards; and flat blocks of black and blue on white cards, "uglier than the page with the AI look". The last one is the lesson for this style: a dense page gets its beauty from **one light and many quiet steps**, not from bold shapes everywhere.

## What makes it Console on any screen

1. **The client's map, full width.** Same regions, same order, same shares (`modern.md`).
2. **One light.** A single luminous colour drawn from the client's brand, with one meaning on the whole page (what came back, what the AI handles). Everything else is a step of ink. Red and amber only on words and figures that report trouble. Count the coloured places in the first view: the main chart, its key, one list of bars. If there are more, take some away.
3. **Figures stand on the ground, without cards.** Label in soft ink, figure at 50 to 54px in medium weight (500, tracking -.04em), one line under it, a hairline sparkline beside it in grey with a dot on today. The row of open figures above and the panels below give the page its rhythm; when every region is a box, nothing breathes.
4. **The main chart is light, not paint.** A smooth line of 2.5px, under it the same hue fading from about 45% (dark) or 26% (light) to nothing, a dot with a soft halo on the latest value. The second series is a thinner line in ink or slate, without a fill. Gridlines barely visible, axis labels standing on them. Never two solid fills on top of each other.
5. **Columns** up to 44px wide, 3px between stacked parts, radius 5, the client's colour at the top fading towards the panel at the foot. The smaller part in near white (dark) or slate (light), never black.
6. **Bars in lists are 6px**, round, in the same colour key as the main chart.
7. **Lists are lists.** One panel, rows of 74 to 106px that share the height, two lines per row, fixed columns, a hairline between rows. Solid button on urgent rows only, soft on the rest, second action as plain text. A round initial in grey gives a list of people some life; the open one is solid.
8. **The window is the page.** From about 1,200px wide, a live desk is exactly as tall as the window (`grid-template-rows: minmax(0, 1fr)` on the body, or the list pushes it open). A list that grows scrolls in its own panel and fades at the edge. A page that is read from top to bottom may scroll; its main chart is in the first view.
9. **List and record in one panel.** The open row is tinted, its record sits beside it in a slightly darker well with its action at the foot.

## Values

| | Dark | Light |
|---|---|---|
| Ground, panel, well | `#090a0d`, `#131519`, `#0c0d10` | `#f3f4f6`, `#ffffff`, `#f5f6f8` |
| Ink, soft ink | `#f3f5f8`, `#9399a4` | `#11141a`, `#5f6570` |
| Hairline, soft fill | white at 7.5% | `#10141c` at 8% and 5.5% |
| Panel edge | `inset 0 1px 0` white at 5.5%, no border | half a pixel at 5%, almost no shadow |
| Example light (blue brand) | line `#62c3ff`, fill `#2a93ff` | line `#0a7fe6`, fill `#2f9bff` |
| Second series | `#e9edf3` | `#4b5567` |

- Type: 14 for support, 16 for text, 20 for headings, 28 for totals in a panel, 50 to 54 for the row of figures. Medium weight for large figures; semibold only for headings.
- Panels: radius 28, padding 28 to 32, 20px apart, 32 to 40px at the edges. Controls are capsules, 40px high.
- Brand mark: two close steps of one hue. No blend from one hue to another.

A smooth line must not pass the real values. Use monotone cubic segments, with this slope at each inner point:

```js
m[i] = d[i-1] * d[i] <= 0 ? 0 : 2 * d[i-1] * d[i] / (d[i-1] + d[i])   // d = slopes between neighbours
```

At 1280 the figures go to 32 to 34px and rows fold to three lines. If the client gave the main chart the full row at that width, so do you. On a phone the regions stack in the client's order and the figures stand two by two.

## It has gone wrong when

- Beside the old page, small, yours looks cheaper. Then it is, whatever the checks say.
- A chart could come from a spreadsheet: flat fills, black next to a primary colour, sharp corners.
- You count more than two kinds of small charts, or every small chart is as loud as the main one.
- A dark, atmospheric page came back as white cards on grey.
- A chart is smaller than on the old page at any width, or something that was in view is gone after two minutes.
