# Mobile apps: what strong ones do

Read this for any iOS or Android app, React Native or Flutter screen, mini program, or web page used mainly on a phone. An app is judged on other things than a website: it is used one-handed, in short visits, many times a week. Being recognisable matters less than being quick and certain.

The patterns come from the store screenshots of 39 shipped apps, the 2026 Apple Design Awards, and Apple's and Android's guidelines, all read on 2026-12-25 (list at the end). Take the reasoning. Never copy a screen, a brand's look, its text or its assets.

## The phone is not a narrow desktop

Shrinking the desktop page is the most common failure. For a client's existing app, keep all of its content and functions; position, size and component are yours to choose again (`modern.md`), and cuts are only suggested in the report. For a new one, before drawing, write three lines:

1. **The visit.** What did the person open the app to do, and in how many seconds? Clear one approval, check one status, capture one thing.
2. **What stays on the desktop.** Bulk editing, wide comparison, set-up. Say so instead of squeezing it in.
3. **What only the phone can do.** Camera, location, notification, voice, lock screen. If nothing here is used, ask why this is an app.

## Choose the shape from the visit

| The visit is | Shape | Seen in |
|---|---|---|
| Decide on what is waiting | **Inbox of decisions.** Only items that need this person. Two or three facts and the action sit on the item, or one tap away | Ramp, Copilot Money, Attio, Expensify |
| Check a live status | **Status first.** The answer in words, large; the picture behind; the cause under it | Flighty, Uber Driver |
| Enter an amount or a choice | **One question per screen.** The value is the largest thing; fees and arrival time stand next to it before the button | Wise, Square |
| Capture something | **Camera or voice first**, then a result to correct, never an empty form | Expensify, Shopify, TickTick |
| Work through a list | **Quiet list.** Type and space instead of cards; adding is always one tap away | Things, Superhuman, Linear |
| Ask and get a result | **Conversation with real objects.** The answer contains a map, a table, a file; the input stays at the bottom | Claude, Kimi, Feishu |
| Look back | **One picture that means something**, a plain sentence about it, then the figures | Gentler Streak |

## Give the app a face of its own

A consumer app that is only tidy looks like every other tidy app. The system parts (bars, sheets, lists, switches) should be familiar and well made: `app-finish.md` has them, with the materials, the type sizes and how to make pictures. Read it before you draw anything. What people remember comes from the content, and it sits on the screen they see every day:

- **Take one thing from the subject and let it carry the main screen.** The cup you are about to get, in its size and milk. The route you ran. The clothes of today laid out as an outfit. The night as it was slept. Draw it from the data and the text of the app, large, and let it change when the data changes. One such thing, well made; a flat block of colour is not it, and neither is a row of small drawings.
- **The ground follows when and where it is used.** In bed at one in the morning: dark, dim, large targets, nothing white. Outdoors in motion: the strongest contrast there is and figures readable at arm's length. At a counter: the picture of the goods. In all other cases near white or near black. **Never pour a saturated colour over half a screen**: it is the quickest way to look cheap, and it was the first thing the client rejected.
- **The second screen has another shape.** Home, player, record and profile do different jobs. If every tab is a stack of the same cards, choose again from the table above.
- **One material rule for the whole app**: what a surface looks like, what the radius is, what the accent does. The variety comes from content and shape, not from a new treatment per tab.

A prototype with several tabs is one app: list the screens and what each is for, then plan all of them before the first line. Look at every one with `look.py --app --do "click('Tab')"`.

## Composition on a phone

- **One screen, one decision.** The first view, without scrolling, holds what it is, why it matters and what to do. Two equal filled buttons mean that the decision was not made.
- **Say the conclusion.** "Running late, 35 min, late arriving aircraft" beats a field called Status. Cause directly under effect.
- **One loud value** if the app has one, 40 to 64pt and not heavy; everything around it at 13 to 17, sorted by grey before weight.
- **Evidence beside the decision.** Show the receipt, the clause, the map in the same view. A link to the evidence is a second visit.
- **Group with space and headings first.** Use a card when the thing is one object that can be acted on by itself. Cards inside cards waste 32pt of width each time.
- **Two-line rows**: subject and value, then reason and time. No third line unless people read it (mail does).
- **A list ends.** Group by what the person must do, not by data type. When nothing is waiting, say so and stop.
- **Colour has a job.** Strong product apps are near neutral with one action colour. State colour goes on the words that carry the state, and never on colour alone.

## Reach and bars

- Main action in the bottom third, full width or nearly, above the home indicator. Destructive or rare actions go to the top or into a menu.
- **Tab bar for places, never for actions.** Three to five, always visible, each with a word. No "More" tab when it can be avoided. A badge only for something that needs this person.
- **Tab bar and action bar do not stack.** On a record, the action bar takes its place.
- Back at the top left, the title short. The system back gesture (left edge on iOS, both edges and the button on Android) must do the same as the button.
- **Sheet** for one short step that belongs to this screen: confirm, pick, fill one field. One at a time, with a way out that saves nothing. Long or multi-step work gets a full screen.
- **Confirm by consequence.** Reversible: act at once and offer Undo. Sends money or a message to others: a sheet that shows exactly what will go, to whom, how much. The button repeats the result.
- A swipe or long press is a shortcut. The same action also exists as something visible.

## Numbers to hold

| | iOS | Android |
|---|---|---|
| Touch target | 44 × 44pt | 48 × 48dp |
| Reading text | 17pt | 16sp |
| Names, values, buttons in the interface | 15 to 17pt | 14 to 16sp |
| Smallest text | 11pt, prefer 13 | 12sp |
| Side margin | 16 to 20pt | 16dp |

- Row at least 56 when it has two lines; main button 48 to 56.
- **Text size is the user's.** Use Dynamic Type or `sp`; on the web `rem`. Check at 200%: rows grow, side-by-side values stack, nothing is clipped, the action stays reachable.
- Respect safe areas: `env(safe-area-inset-*)` with `viewport-fit=cover` on the web. Content scrolls under the bars; targets do not sit there.
- **Fill every phone.** Phones are 320 to 440 wide and up to 956 high. An app that stops at `max-width: 390px` or 844 high shows bare page on both sides of an iPhone 17 (402). Draw a frame around the app from about 500 up, not below.
- **The strip behind the clock belongs to the screen.** iPhone Safari ignores `theme-color`. It paints that strip from an element that is fixed or sticky at the top edge (full width, opaque `background-color`, 12px high is enough, **on top of the content**: one that lies under it was ignored on a page that scrolls), and otherwise from the `body` background; the strip behind its toolbar works the same way at the bottom. So give `body` the colour the screen ends in, and when the top has another colour add `.strip` from `assets/app-kit.css` as the first child of `body`; it has a `z-index` and fades out downwards, so nobody sees it. Change `--top` with the tab. `look.py` prints `strip behind the clock` and `not filled` when these are off.
- **A face the phone does not have.** iPhones carry no Chinese serif, kai or round face: Songti SC, STSong, Kaiti SC and Yuanti SC are on Macs only, and on the phone the words turn into PingFang. DIN Alternate, DIN Condensed, Avenir Next, Futura, Didot, Baskerville, Georgia and `ui-rounded` are there for Latin letters and figures. If the look rests on a Chinese face, ship a font file the client has a licence for (cut down to the words used), draw the few letters of the title, or choose a look that holds in PingFang. Say in the report which one it is.
- Check the smallest phone (320 to 360 wide), a common one (390 to 412), the largest (440), dark appearance, and the keyboard open. The field and its button must both stay visible above the keyboard.
- Right keyboard for the field: numbers, email, one-time code. Web inputs at 16px or more, or iOS zooms.
- Movement explains where a thing came from: push for deeper, up for a sheet. 200 to 350ms, interruptible, off with Reduce Motion. One light haptic on a completed decision, none on taps.

## Follow the platform, own the content

Use the system's navigation, sheets, pickers, share and text selection. People know them, and they bring accessibility with them. Identity goes into the content: the picture, the numbers, the words, one accent. Do not put an iOS tab bar and chevrons on Android or a floating action button on iOS out of habit; share the tokens and the content structure instead.

Glass and blur belong to bars, top buttons, menus and notices. How clear or solid it is changes with the system: `now.md`. Glass cards in the content are a tell (`tells.md`).

**Chinese apps.** Dense service grids (Alipay, Umetrip) work for super-apps with dozens of entry points and people who know where each one is. They are not a model for a tool with three jobs. Worth taking from strong Chinese apps: short labels of two to four characters, the price or the result fixed at the bottom (Huolala), search at the top, a large-text mode (Alipay). Let Chinese labels wrap between words, and test names of companies with 15 characters or more.

## What makes an app look generated

- Greeting plus avatar plus notification bell, then a gradient balance card, then four round icon buttons, whatever the product does.
- Every group in a rounded shadow card of the same size; three KPI tiles squeezed into 390pt.
- A plus button in the middle of the tab bar with nothing important to add.
- A donut chart on the home screen that answers no question.
- The browser's own date field, one character as an icon, line icons everywhere, heavy type in every row.
- Placeholder people, round figures, perfect names of equal length.
- A drawn phone with a fake status bar inside a real app.
- Only the happy path: no offline, no empty list, no failed upload, no long name.

Many concept shots on Dribbble show exactly this set. Use them for composition; use shipped apps for truth.

## Second look, on the phone

1. Render at 390 × 844, 320 and 440 wide (`look.py --app` does all three), light and dark, text at 200%.
2. Go through **Last look** in `app-finish.md`, on every tab. Then cover everything but the first view. Is it clear what is waited for, and why?
3. Can the main action be reached with the thumb of the hand that holds the phone?
4. Count the taps from opening the app to the finished job. Remove one.
5. Break it: aeroplane mode, empty, 15-character name, a figure with seven digits, keyboard open.
6. Go back with the system gesture from every screen and sheet.

`scripts/undefault.py` reads web source. For SwiftUI, Compose and Flutter work through this list by hand, and say so in the report.

## Where this was seen

Screenshots on store pages are chosen by the makers and show no error states or movement. Treat them as evidence for composition, not for behaviour.

| Field | Apps |
|---|---|
| Money and approvals | Ramp, Mercury, Expensify, Copilot Money, Wise, Revolut, Monzo, Square |
| Work | Linear, Things 3, Superhuman, Attio, Slack, Notion, TickTick (滴答清单), Feishu, DingTalk |
| AI | Claude, ChatGPT, Gemini, Perplexity, Granola, Kimi, Doubao, Qwen |
| Status, field, commerce | Flighty, Uber Driver, Shopify, Airbnb, Huolala (货拉拉), Umetrip (航旅纵横), Dewu, Alipay, Xiaohongshu |
| Craft, award winners and finalists | Moonlitt, Structured, Gentler Streak, Tiimo, CapWords |

Guidelines: Apple HIG on [layout](https://developer.apple.com/design/human-interface-guidelines/layout), [tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars), [sheets](https://developer.apple.com/design/human-interface-guidelines/sheets), [toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars), [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility); Android on [navigation](https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns), [edge to edge](https://developer.android.com/design/ui/mobile/guides/layout-and-content/edge-to-edge) and [touch targets](https://developer.android.com/develop/ui/compose/accessibility/api-defaults); [Apple Design Awards 2026](https://developer.apple.com/design/awards/). Sizes and ranges without a guideline behind them (loud value, row height, durations) are this skill's own working values.
