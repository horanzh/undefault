# Style: Airy

The bold one of the two everyday styles. One thing on the screen is large, the controls float above solid cards, and there is one strong colour. Read `modern.md` first; this file only holds the look.

**Use it when** the screen should make an impression: people come to see a result, a customer or an investor will be shown it, or it is a consumer product opened for a minute at a time.
**Not for** long forms, long reading or rows by the dozen (`style-calm.md`), or people who work through a queue for hours (`style-console.md`).

## What makes it Airy on any screen

1. **One thing is large**, inside the region where the client has it. If the page has a main chart, that chart is it. Otherwise a figure at 56 to 72px, or a picture, or the text itself. With no figure worth that size, the title goes to 34 to 44px and nothing else competes. Never enlarge a greeting to fill the role.
2. **Things float.** Navigation is a glass capsule, at the top on wide screens and at the bottom on phones. A main input may be a capsule too.
3. **Cards are separate and generous.** Radius 24 to 32, 24 to 32px of padding, 14 to 20px between them, white on light grey, no visible border. On a desktop no shadow either; on a phone the hairline and the faint shadow of `assets/app-kit.css`. Split them by what the person has to do, not one card per fact.
4. **The main action is solid**: near-black on light, near-white on dark, capsule shape, 44px. One or two in view. Next to it a soft grey fill, then plain text.
5. **One strong colour**, the client's, on the one thing that carries the screen. Everything else is neutral, plus red for trouble.

6. **The size comes from type and space, not from inventing pictures.** A part and its total are a plain bar, 12 to 16px high, or a ring, with their numbers right above it. If the large figure is about something else, a line or a card of its own keeps the two apart.

On a phone, one card has one job. The large figure and its ring or bar are the first card; other figures follow in a quieter row or a second card.

## Values

- **Glass only on controls**: the navigation bar, a notice, a menu. More solid than clear, with a dark hairline at the edge and a brighter highlight on top (`now.md` has what the current system does). On the web:

  ```css
  background: rgb(255 255 255 / .84);
  backdrop-filter: blur(22px) saturate(1.8);
  box-shadow: inset 0 1px 0 rgb(255 255 255 / .95), 0 0 0 .5px rgb(13 15 18 / .08), 0 10px 30px rgb(13 15 18 / .12);
  ```

  Work out text contrast over the darkest and brightest thing that can scroll underneath; at .72, grey labels fell to 2.9:1 over a black button. Give `prefers-reduced-transparency` a solid colour.
- Light: ground `#f1f2f5`, card `#ffffff`, ink `#0d0f12`, muted ink `#63686f`, soft fill `#e9eaee`. Dark: `#000000`, `#1a1b1e`, `#f4f5f7`, `#a2a7af`, `#2d2f34`, glass at .88.
- Type 13, 15, 17, about 30, then the one large size (a phone app has its own scale in `app-finish.md`). Tighten tracking on large Latin figures only, never on Chinese.
- Inner radius = outer radius minus the gap. Capsules look wrong when the rest is square.
- Motion: an item moves to its new place when its state changes. Ease out, no overshoot.

Follow the platform's logic, not Apple's trade dress: no SF Symbols or Apple artwork on the web.

## It has gone wrong when

- Glass appears on content cards.
- Every card has a solid black button, or every group of facts has its own card.
- Two things are large, or a graphic is louder than the figure it belongs to.
- Rows show through the gap between a floating bar and a button beside it. Fade the page out behind them.
- Someone asks what the graphic means.
