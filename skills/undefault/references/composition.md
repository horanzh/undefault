# Composition: what strong screens do

Read this before Build. Removing defaults makes a screen tidy; composition makes it good. The patterns come from looking at real work on 2026-12-25 (list at the end). They describe structure and reasoning. Never copy a layout one to one, a brand's look, its text or its assets.

**On a client's existing screen, compose with what is there.** Keep every item. In a Remake the order of the regions, their share of the screen and the charts stay too; you design what is inside them (`modern.md`); in a Clean, use only size, weight, spacing, dividers and surfaces.

## Study before you draw

`now.md` covers what is current. This is about composition: if you have a browser, look at three to five pieces for this exact job ("invoice matching", not "dashboard"). Prefer shipped products; concept shots are good for composition and unreliable for states, contrast and real data. For each, write one line: **what gets the most room, what sits next to the decision, what was left out.** Take the reason, then solve your own case. If you cannot say why something works, leave it.

Showcases have fashions too. If four of five pieces share a trait (3D scenes, tiny monospaced capitals, slow fade-ins), it is a trend, not a lesson.

## Operate: choose the shape from the work

| The work is | Shape | What makes it good |
|---|---|---|
| Clearing exceptions that need evidence | **Queue + evidence + decision.** Narrow list, wide record, actions at the foot of the record | Deciding never needs another page. After a decision the next item is one click away |
| Watching and acting on one screen | **Row of figures + queue as one list + what is running + a chart that never leaves the view** (`style-console.md`) | A growing queue scrolls in its own card |
| Comparing two sources | **Paired columns**, one row per fact, difference at the right | Matching rows go quiet; the row that differs carries the only colour |
| Producing a document | **Form + live document** | The result is visible while typing |
| Finding one among many | **Dense table + side panel** | The list keeps its place while the record is open |
| Watching a run | **Steps + current output** | The present step is open, finished ones fold |

Four equal KPI cards above a table is none of these. It is what appears when nobody asked what the work is.

- **The title states the finding.** "Ocean freight billed ¥1,260 over contract" beats "Invoice details". The number, the object and the direction are in the sentence.
- **Give the main area at least twice the room** of anything beside it. Equal boxes say that nothing matters more.
- **Two-line rows**: name and amount first, reason and date under them in muted small text. It holds more than five columns do and scans faster.
- **One loud number per view.** Its companions are a size or two smaller. Cents may be smaller than the whole amount.
- **Buttons carry the outcome**: "Return at ¥17,160" rather than "Confirm".
- **Quiet chrome.** Navigation recedes in small, muted text so that the record is the brightest thing.
- Small type is fine when it is organised. Linear's product type is mostly 12 to 14px at two weights; hierarchy comes from weight, ink and position.

## Persuade: choose one carrier

Strong pages have one thing you could describe on the phone. Pick the carrier that fits the subject:

- **The product at work**, large and readable, mid-task, with real content.
- **The real object**: the book, the waybill, the machine, photographed or drawn with care.
- **A world of its own**, when the brand has the budget to finish it. Half finished, it looks generated.
- **Type alone**, when the sentence is strong enough to stand by itself.

Everything else gives way. The first view must be complete without waiting for an animation: several admired sites showed an empty hero for their first seconds. Do not copy that.

## Small parts that give a screen away

**Tag or badge**: `display:inline-flex; align-items:center; height:20px; padding:0 8px; white-space:nowrap; flex:none`. Inside a flex row it needs `align-items:center` on the row or `align-self:center` on itself; otherwise it stretches to the height of the button beside it. Left and right padding are equal and always larger than the space above the text.

**Rows with mixed content**: use fixed grid tracks. With `space-between`, the middle item drifts as the text around it changes.

**Buttons in one row** share one height. **Icon and text** share a centre line. **Amounts** end on one right edge, currency included.

## The second look

Run the third pass in `passes.md` on the rendered screen. Then zoom in on every tag, button, input and icon: is anything stretched, cramped, clipped or off centre? Last, put it next to your reference pieces, name the one respect in which yours is weakest and work on that.

## Where this was seen

| Work | Lesson taken |
|---|---|
| [Assay, invoice issues](https://dribbble.com/shots/27808889-Assay-AI-Invoice-Issues-Dashboard-Animation), Dipa Inhouse, Dribbble | Queue, paired comparison and decision in one view; the title is the finding |
| [HomBee, invoices](https://dribbble.com/shots/27972315-HomBee-Invoice-Payment-Management-Dashboard), Trexa Lab, Dribbble | Two-line rows; the open record beside the table |
| [Invoice Maker](https://dribbble.com/shots/27007735-Invoice-Maker-Dashboard), Cansaas, Dribbble | Form next to the live document |
| [Mercury](https://mercury.com/) | One loud figure, smaller cents, quiet companions |
| [Linear](https://linear.app/) | Small type in two weights; receding navigation |
| [Attio](https://attio.com/) | The product mid-task as the carrier of the page |
| [Stripe Press](https://stripe.press/), via Site of Sites | The real object carries everything |
| [Hyro](https://www.hyro.ai/), via Site of Sites | A finished world of its own for an AI company |

Awwwards was browsed too; its current winners are mostly portfolios and studios, useful for persuade surfaces and rarely for product UI.
