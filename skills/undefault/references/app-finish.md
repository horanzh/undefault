# The finish of a phone app

Read this with `mobile.md` for every phone app, and for the phone width of a website. `mobile.md` says what goes on a screen. This file says why one app feels made and the next feels like a wireframe with a colour poured over it.

Five apps from this skill were rejected with "the quality is very poor", although every check passed and each had a layout of its own. Laid beside about fifty shipped apps on Mobbin (25 December 2026; names at the end), the same things were wrong every time:

| Ours | Theirs |
|---|---|
| A flat block of mint or olive covers half the screen | Ground near white or near black. Colour comes from the content, or as light at the top that fades out |
| Titles at 28 to 36, headings at 20, every row in bold | Titles at 20 to 24, headings at 16, rows at 15 medium. One large figure at most. Order comes from grey steps |
| A bar glued to the edge with thin icons; the selected one only changes its colour | A floating capsule of glass. The selected icon is solid and sits in a soft pill |
| No controls at the top, or a grey square | Floating round buttons, a pair in one capsule |
| Flat white boxes, flat grey boxes | A hairline of 7% black, a wide faint shadow, and an inner layer: a slot for the icon, a raised thumb in the switcher |
| A character of the alphabet or one Chinese character as an icon | A solid icon in a tile, a picture, a face, a logo |
| Drawn houses, cups, clothes like clip art | Real pictures; or very large simple shapes with light in them; or one object with real light |
| The browser's own date field, `12/25/2026` | The app's words, "明天 7:30", and the phone's picker behind them |
| Three grey "Redeem" buttons in a column, a row of empty grey bars | One main button; a small round icon button or a chevron in rows |
| Eight strong colours in one ring | One or two hues; today or the leader is strong, the rest pale |

## Start from the kit

`assets/app-kit.css` holds the material: surfaces with an edge and a shadow, dark surfaces made of light, top buttons, the glass tab bar, rows, tiles, buttons, switcher, switch, sliders, pickers, sheet, grain. `assets/app-icons.svg` holds 90 icons, most of them as a line and as a solid (`name-on`). Copy the parts the app uses into the page. Drawing your own switch or your own bell takes longer and comes out worse. A project with its own component library keeps it; take the values from here.

**The kit is not the look.** Two apps from the kit with other words on them would be the next template. For each product decide, and write down before the first line:

1. **Ground**: near white with a trace of warm or cool, or near black. Dark when it is used in the dark or shows pictures and sound.
2. **Where its colour comes from**: the cover, the photo, the weather, the state of the day, the brand. It appears as light at the top (`.sky`), in that content, and on the one thing that is on. Nowhere else.
3. **Face**: a second face for titles and figures if the product has a character for it. Latin letters and figures can have one on every iPhone (`mobile.md`, Rules). In a Chinese app the figures and the pictures carry the character, the words stay PingFang.
4. **Shape**: one radius and one shape that comes back: a circle, a soft square, a ticket edge, a tab on a folder.
5. **The one thing people remember.** One, on the screen they see every day (below).

## Type, smaller than you think

| Part | Size / weight |
|---|---|
| Title of the screen | 20 to 24 / 600, or 17 / 600 centred between two buttons |
| Section heading | 16 to 17 / 600 |
| Name in a row, button | 15 to 16 / 500; button 600 |
| Text | 15 / 400 |
| Support: time, place, unit | 13 / 400, second ink |
| Tab label | 11 / 500 |
| The one large figure | 40 to 64 / 500 to 600, its unit, currency and decimals at 40% of the size in the second ink |

- **At most one text over 28 on a screen**, and none is fine. If the app has no figure worth it, the picture is the large thing.
- **Weight is the last tool.** Before a line gets bolder, make its neighbour grey. Two greys in one line sort it without a second size: "明天 / 星期三", "¥128 .50".
- Under 15% of the characters in 600 or more. A row where name, value and button are all bold has no order.
- Text on the phone is short lines: 12 to 20 characters. Let long titles take two lines at 1.3; do not shrink them.

## Light, edge, layer

- **Card**: white on near white, `--lift`. The hairline is what makes it crisp, the shadow is hardly seen. A white box without either looks like a hole.
- **Dark**: layers of white at 7, 12 and 18%, a thin bright line at the upper edge. No grey paint, no glow around boxes.
- **Inside a part there is one more step**: the icon in a tile, the raised thumb in a sunken track, the inset field in a sheet. One, not three.
- **Light at the top** starts behind the clock, takes a third of the height at most, and is gone before the list begins. It may change with the content: gold on a good day, the colour of the cover, the time of day. Two hues of one family, never a rainbow.
- **A picture throws its own colour** as a soft shadow. A button may have a faint edge of light on top. Nothing else shines.
- Groups of rows share a card; rows on the bare ground are as good when each begins with a picture. Never a full-width grey band between sections.

## Parts

- **Row**, 56 to 76 high: something to look at (40 to 80), name and one line of support, one value or one small control. The line between rows starts at the text. Put a small mark on the corner of the picture instead of a third line.
- **Top**: title left with a pair of buttons right, or centred between two round ones. Search, filter, add, settings, share belong here if the app has them. Do not add functions it does not have; a page with none has only its title.
- **Tab bar**: capsule, 3 to 5 places, solid icon and pill for the current one, page fades out below. An always-present action (add, scan, search) may stand beside it as a round button of its own. On a record or in a player it leaves. Two good apps may have the same bar; do not bend it to look different, spend that effort on the content.
- **Buttons**: one main button, capsule, 48 to 52, near black or the accent. Beside it a round icon button or plain text. In rows an icon button of 36 (44 to the finger) or a chevron.
- **Switcher** for two to four views of one thing, **chips** that run off the edge for filters, **switch** for on and off.
- **Sheet**: 32 radius, grabber, the screen behind dimmed, one button at the foot. Choices in it are rows with a check mark or big tiles, not radio dots.
- **Date, time, number**: `.pick` with the app's words. Numbers with a stepper or a dial. No raw `<select>`, no `mm/dd/yyyy`.
- **Charts**: one hue. Bars with round tops, the current one strong and its value above it, the others at 25%. Lines 2 to 2.5 thick with a dot at the end and light fading below. Two or three labels on the axis, no grid. A week is seven small columns or dots with today marked, not a table.
- **Empty, done, locked**: one object or shape, one line, one button.

## Screens people already know

| Screen | What the good ones do |
|---|---|
| Player | Cover 60 to 80% wide, ground tinted from it, round solid button of 64 to 72 between back and forward, thin line, a row of quiet round tools. The small player floats above the tab bar with its progress in its own edge or fill |
| Recipe | The dish large and to the edge, title on the sheet that overlaps it, amounts in a column of their own before the names, steps one at a time while cooking with the timer in the step |
| Trip, day plan | One line of time at the left. What is next is large with its picture, what is done folds into thin rows, days as a strip of dates |
| Home, devices | On is a bright tile with a coloured icon, off sinks into the ground. The tile is the switch. Rooms as chips. State of the house in one line of small pills |
| Learning | One word or question on the screen with much air, answer buttons as full-width soft cards, progress as a thin line at the top, the end as one figure and one object |
| Money | One amount, its change beside it, a line without grid, then rows by day. Categories have a tile each and a thin share, not eight colours |
| Health, habit | One ring or curve with the state in a word, a strip of the week, then short rows |
| Shop, food | Photos carry it. Price medium, not red. A round add button on the picture |

Take the reason, not the screen. Your subject may have a better answer.

## Pictures when there is no photo

Use the photos, covers and logos the client has; never leave them smaller than they were. With none, choose one of these, and draw one good picture instead of eight small ones:

- **Light field.** Three or four circles in two or three related hues, blurred by 30 to 60px, on a deep ground, with `.grain` on top. For sound, mood, sleep, covers. Shift position and hue per item so that a set belongs together.
- **Horizon.** Three to five huge curves, each with a gradient from light at its edge to deep below, cropped by the screen, a haze between them. For places, weather, nights.
- **One object with light.** Body gradient from the lit side to the shade, a thin bright rim, a soft contact shadow below, no outline. Few parts, large. For things: a pan, a plant, a suitcase.
- **Type as picture.** Two characters or a number set huge and cropped on a gradient. For covers and tickets.
- **The data itself**: the route, the wave, the week.

What fails: outlines in black, flat colours without light, many small objects, faces, one drawing used for every item. If a drawing looks like clip art at full size, take it out and give its room to type or a light field.

**A list of things needs a picture for each thing.** If the old page had one per item, keep one per item and at least as good. If ten different pictures are out of reach, use tiles with ten different solid icons, not ten grey squares.

## On a website, at phone width

The same eye judges it. Shrunk desktop sections in one long column look as poor as a flat app.

- Title 32 to 40 at most, body 16, headings 24 to 28; sections 56 to 72 apart, not 120.
- The picture goes to the edges of the screen. Cards of equal rank become a row to swipe, with the next one looking in, or rows with a picture; not six full-width boxes under each other.
- The header is a floating capsule or one line with two round buttons. The main button stays at the thumb once the first one has scrolled off, if the page sells something.
- Long sections of words fold or shorten into rows that open. All content stays reachable.
- Two solid colour blocks in a row become one.

## Last look

`look.py --app` prints what it can measure: flat ground in a strong colour, too much bold, large text, a bare date field, one character as an icon, a selected tab that is not solid, surfaces without an edge. Then put `phone.png` beside the best app you know in this field and answer honestly:

1. Would this pass for a screenshot in the App Store?
2. Which part looks like a wireframe? Usually the icons, the drawing or the bar. Replace that part, do not adjust it.
3. Cover the words. Is there still something to look at, and one thing first?
4. Is each tab as finished as the first? The third tab is where the care runs out.
5. What will someone describe to a friend? If nothing, point 5 of the list at the top is missing.

## Where this was seen

Mobbin, iOS, screens and patterns (home, chart, player, recipe, timeline, task, quiz, progress, empty, success, map, settings): Airbnb, AllTrails, Apple Home, Atoms, Attio, Bevel, Bon Appétit, Brink, Buddy, Clubhouse, Copilot, Craft, DICE, Dimensional, Erewhon, Family, Gemini, Gojek, Google Maps, Headspace, Hims, How We Feel, Imprint, Instagram, Kitchen Stories, Lightyear, Linear, Luma, Monzo, Muse, N26, Opal, Open, Popcorn, Rainbow, Shop, Spotify, stoic, Tasty, Tiimo, Timeleft, Toss, Trust Wallet, Turo, Vocabulary, YouTube Music. Sizes were measured on a few of them (Luma, Monzo, Bevel) and are otherwise this skill's working values. Structure and reasons only: no screen, text, picture or brand look is copied here, and none should be copied from there.
