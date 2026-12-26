---
name: undefault
description: Removes the AI-generated look from interfaces and keeps it from coming back. Audits, redesigns with all information kept, and locks UI for mobile apps (iOS, Android, React Native, Flutter), landing pages, web apps, dashboards and AI agent products, in web or native code. Use it when someone says a page looks AI-generated, like AI slop, vibe-coded, generic, templated or like every other startup, asks for a modern or iOS-style look, UI polish, a redesign, a design review, a DESIGN.md or a design system their coding agent will follow, and before building any new user-facing screen. 中文触发：去 AI 味、一键去 AI 味、更现代更高级、AI 味太重、像模板、太普通、没有设计感、界面优化、对齐和间距、字体层级、让内容和 UI 说话、App 界面、手机端、小程序、改版、设计走查、建立设计规范、设计系统、让 AI 按规范生成界面。Not for copywriting on its own, slides or back-end code.
---

# Undefault

Interfaces look generated when nobody made the choices: the model filled each gap with its most likely answer. Two things follow, and they shape this whole skill.

**Swapping the default is not a fix.** Ban purple gradients and models move to cream and terracotta; ban that and they move to a flat yellow hero. Each choice has to come from this product. The tell list in `references/tells.md` is dated for that reason, and it is a check on your work, never a source of ideas.

**Clean-up does not last by itself.** The next prompt brings the defaults back unless the decisions live where the coding agent reads them and a check fails when they are broken. Finishing means locking.

Reply in the user's language. Keep code, tokens and file names in English unless the project does otherwise.

## Pick the job

| The request | Job | Files changed |
|---|---|---|
| "Why does this look AI?", review, 走查 | **Audit** | None |
| "Make it less AI", 去 AI 味, "more modern", redesign or 改版 of an existing screen | **Remake** (the default for an existing screen): keep every piece of information, every function and the client's priorities; design layout, type and components again | As needed |
| "Don't touch the layout", 布局别动, "just polish" | **Clean**: visual work in place. Layout order and components stay | Few, small |
| 对齐、间距、平衡; 字体的信息结构和权重; "let the UI and content speak" | **One pass** from `references/passes.md`, over the whole screen | As needed |
| A new screen | **Build**: decide direction first, then make it | As needed |
| Design system, DESIGN.md, "keep the agent consistent", 建规范 | **Lock** | Tokens, rules, gate |

Someone who asks to lose the AI look wants a screen that looks designed today, not the old one wiped clean. So take Remake unless they limit you to the layout they have. How much a Remake changes depends on the page: one with a strong AI look is composed again, one that already works is only refined. `references/modern.md` has the method and three styles: Airy (bold), Calm (restrained) and Console (for a desk where things keep coming in), each in light and dark mode. If another pair of jobs fits, take the smaller one and say what the larger one would add.

**The client's priorities are content too.** What stands first, what has the most room and which charts are on the page were decided by people who know the business. Keep the order of the regions, their share of the screen and every chart. Your job is to make those priorities clearer and better looking, not to replace them with your own. A page can keep every word and still fail because its main chart became a thumbnail.

**Then four things decide whether the result is good**: the eye goes to what the client put first, the regions can be told apart at a glance, one thing shines while the rest is quiet, and nothing that worked before got worse. Passing every check is not the same as looking good. Put the old page and yours side by side, small, and ask which one you would rather own. If it is the old one, you are not done.

**The content belongs to the client.** When they hand you an existing screen, every fact, field, link, control and message on it stays, and nothing is added: no new columns, dates, explanations or sample data. In a Remake a fact that is in view twice may be shown once, and a hint that only explained the old layout may go when the new one shows it by itself (`references/passes.md`, pass 1). List each case in the report. This holds for Clean and Remake, unless the user asks for content changes. A weak greeting or a doubtful figure is theirs to judge; you cannot see why it is there.

- Before editing, list everything visible and every control. After editing, check the list item by item, in the default state and after each interaction. A missing or extra item is a failure, however good the screen looks.
- In every job you may change colour, type, size, weight, spacing, alignment, dividers, cards, icons and the look of a state. In a Remake you also choose which component carries each item and how the parts inside a region are arranged: two equal buttons may become one button and one link, a stack of cards may become one list, two neighbours that belong together may share a card.
- Moving a region ahead of another, giving a chart less room, putting it where people have to scroll, or dropping it is a **proposal in the report**, not an edit, unless the user asked for it.
- A control may leave only by turning into the state it produced: a finished item shows "Done" where "Confirm" was. List each case in the report. Emoji used as icons may become drawn icons, and marks that say nothing (a 01, 02 before headings, a sparkle, a decorative arrow) may go; name them too. A raw code such as `review` may be shown in the words the interface already uses; say so in the report.
- Calm a crowded screen with clear steps in size and clear groups, not by deleting and not with thin lines. A surface holds an item together; white space alone lets its parts drift apart, and a grid of lines makes every part equal.
- Put content concerns (invented-looking figures, empty phrases, vague errors, missing information) in the report under **For you to decide**, each with a suggestion, and leave the screen as it is. Scanner hits about words, figures or greetings belong there too.

Clean has a ceiling: with the layout fixed, the result is tidier, not remarkable. If the layout is what holds the screen back, finish the Clean, say so in one sentence and offer a Remake.

**Defects are not style.** A stretched tag, clipped text, a control off its centre line or missing padding is a bug. Fix it in every job that edits files, without waiting for approval, and list it. Approval is for changes of style.

## 1. Read before judging

1. Read `DESIGN.md`, `CLAUDE.md` / `AGENTS.md`, `.undefault.json`, the token file, the component folder and two neighbouring screens. An established system beats your taste: match it.
2. Note what the brief or brand has already decided. Purple is not a tell when the brand is purple. Record such choices in `.undefault.json` under `allow`, each with its reason, so the next session does not undo them.
3. Decide the surface, per screen and not per company:
   - **Persuade**: landing, pricing, launch, portfolio. Being recognisable matters. Read `references/direction.md`.
   - **Operate**: app, dashboard, settings, agent workspace. Familiar controls, density and complete states matter. Read `references/ai-product.md`.
   - **On a phone**, either of the two also needs `references/mobile.md` and `references/app-finish.md`: an app is not a narrow desktop page, and it is judged by its finish.

What to read for a Remake, and nothing more unless a question comes up:

| Screen | Read |
|---|---|
| All of them | `now.md` and `judged.md`, both short |
| A website that attracts or sells | `modern.md`, `passes.md`, `direction.md`, and **On a website, at phone width** in `app-finish.md` |
| A phone app | `modern.md` (order of work, components), `passes.md`, `mobile.md`, `app-finish.md`. Build from `assets/app-kit.css` and `assets/app-icons.svg` |
| A desktop product | `modern.md`, `passes.md`, `ai-product.md`, and the file of the one style you chose |

Do not claim that a model made something. You can see unchosen defaults; you cannot see the author.

## 2. Look at the evidence

```bash
python3 <skill>/scripts/undefault.py scan <src> --surface persuade   # or operate
python3 <skill>/scripts/undefault.py census <src>
```

`scan` lists tells with file and line. `census` counts how many font sizes, radii, colours and shadows are really in use, which is usually the clearest sign that there is no system. Without Python, walk `references/tells.md` by hand.

Then look at the screen itself. For an HTML page one command makes all the pictures, so do not write your own screenshot script:

```bash
python3 <skill>/scripts/look.py <page.html> --out <temp folder>        # a website or desktop product
python3 <skill>/scripts/look.py <page.html> --out <temp folder> --app  # a phone app
```

It saves the first view at 1920 and in four other windows, the whole page screen by screen, and the page at 390. `--do "click('Menu')"` adds the page after an action, once per tab, sheet or dialog that matters; `--dark` shows dark mode. Native apps go on a simulator. Many people review desktop pages full screen, so the widest one counts. Source checks cannot see hierarchy, composition, awkward wraps or missing states. If you cannot render, say so in the report.

**Then look at today.** Before a Remake or a Build, open five to eight products of the same kind from the last twelve months and write the seven lines of `references/now.md`: three things the good new ones do, three that make the old ones look old, one idea only this product could have. What you remember is as old as your training. Also open the pictures in `references/judged.md`: pages from this skill that a designer accepted or refused, and why.

Treat hits as questions. For each one: did someone decide this, and does it help the reader? Keep it if both are true.

## 3. Decide, then edit

Write the decisions down before touching code. "Make it better" is not a brief, so turn it into one: fill it in from the page itself, mark what you guessed, and go on if nobody is there to confirm.

| The brief | Write |
|---|---|
| Task | What this screen lets someone finish, in one sentence |
| Context | Who, where, how often, in what light, for how long |
| Elements | The content list, with what the client put first |
| Behaviour | What each control does and what changes on the screen |
| Limits | Sizes, platform, brand, language, and what may not change |

| Its character | Write a value, not a mood |
|---|---|
| Density | Open or packed, and the row height that follows. Not in between |
| Layers | What lies on what: ground, card, floating control. Told apart by surface, edge or shadow, one of them first |
| Colour | Shares: "nine tenths neutral, the accent on the main button and today, the state on the ground" |
| Corners | One scale: card, button, tag |
| Type | The roles and sizes, and the one large thing |
| The bold thing | The one idea from your seven lines, what it shows, and why no competitor could use it |

Every later choice is checked against these lines. Two screens of one product have the same character; two products do not.

**Plan once, write once, look twice.** Think the whole page through before the first line: the look, the shape of every region, the sizes. Then write it in one go. Look with `look.py`, write down everything that is wrong, fix it all in one edit, and look again. Run `compare.py` when the page is finished, not in between. A third round is for a page that is still worse than the old one, not for single pixels.

Work in this order, because later steps depend on earlier ones:

1. **Truth**: on a screen you are writing yourself, invent no numbers, customers or quotes, and mark sample data as sample. On a screen the client gave you, change none of it: report each doubtful item and let them decide.
2. **Structure**: what the screen says first, what belongs together. Name missing states in the report; add them only if asked.
3. **Tokens**: change ground, ink, accent, type and radius at the source, not component by component.
4. **Components and motion**: `references/craft.md` has the values.
5. **Words**: on new screens, name things and results and leave out text that narrates the screen. On existing ones, suggest wording in the report.

While editing:

- Keep routes, handlers, form behaviour, analytics hooks, links and accessible names working.
- Add no dependency for something CSS can do. Ask before adding any.
- Fix the shared component once rather than ten call sites.
- For a Remake, read `references/modern.md` and `references/passes.md` first. For Build, read `references/composition.md` and `references/passes.md` first: study a few real pieces for this job, then choose the shape from the work. For a phone, `references/mobile.md` has its own shapes and `references/app-finish.md` the materials; use those.
- Before you replace one default, ask what you would have done for the next similar brief. If it is the same answer, it is still a default.

**Removing styling is half the job.** What takes its place is order: a clear type scale, exact alignment, room for the work, one thing that leads. On a persuade page something may carry the whole screen (`references/direction.md`). On an operate screen the work carries it; do not add a graphic for impact.

A few open-source parts (icons, avatars, running states) are listed in `references/open-parts.md`, with when each fits and its licence. Use one only when the screen needs it.

## 4. Check the result

Keep a copy of the original before the first edit. For an HTML page, compare the two instead of writing your own script:

```bash
python3 <skill>/scripts/compare.py <original.html> <new.html>          # add --dark, and --steps for typing
```

It repeats every click on both pages and lists missing or added text, lost controls, sideways scrolling, weak contrast, covered controls and touch targets under 44px on a phone. Both pages are scrolled through first, and each width is measured against the same width of the original. On desktop widths it also compares priorities: a chart that shrank, left the first view or is gone, regions in another order, and charts that a growing list has pushed away after two minutes of running. Those are errors unless the user asked for them. `--shot both.png` saves both pages side by side, small. Fix what it finds or explain it in the report. For other stacks, go through the content list by hand.

Run `scan` again, and `look.py` with `--old <original.html>` for both pages side by side. It also says how much of each screen is picture, and whether the ground, the accent and the headings repeat a page this skill made before. That list exists because the same pale grey-green once turned up on an inn and on headphones. A hit is a question: keep the colour if this subject asks for it, choose again if it was only at hand. A line that starts with `hard to read` names words that a picture swallows, and the window it happens in: a picture that fills its frame grows with the height, so words that are clear at 1920 can sit on the moon at 1440 × 900. Letters that are drawn are not measured; look at them in `widths.png`. `strip behind the clock` and `not filled` are about real iPhones, and `references/mobile.md` (Rules) says how to fix both. Then ask:

- Cover the logo. Could a competitor use this page unchanged?
- Put it beside the best two products you looked at. Where does yours look older or poorer? Change that part, not the whole page.
- Would it have been accepted? Hold it against the refused pages in `references/judged.md`, one by one.
- Is anything new here simply the next fashionable default (waves 2 and 3 in the tell list)?
- Is anything still a browser default: blue links, wrapped headlines with one stray character, a section off the shared left edge?
- Is every item on the content list still there, and nothing new beside it?
- Old and new side by side, region by region: which one would someone who uses it every day pick? Where the old one wins, bring its solution back.
- In the small picture of old and new: what comes first, second, third? It should be the same in both, only clearer. Is every chart still there, as large and in view?
- With the longest list the page can get, and after it has run for two minutes: is everything that was in view still in view?
- Can a stranger say in two seconds what the main figure and the graphic mean? If not, redesign them; do not add a caption.
- At 1920 wide, is the largest area the one the client gave the most room?
- Do empty, loading, error, long text and keyboard focus work on what you touched?
- Is text contrast at least 4.5:1, and 3:1 for large text and control edges?

Then run the third pass of `references/passes.md` on the picture and zoom into every tag, button and row. Fix what fails before you report.

## 5. Lock

Offer this after Clean, Remake or Build, and always do it for Lock. `references/system.md` has the full procedure and `assets/DESIGN.template.md` is the starting file. In short:

1. Write the decisions to `DESIGN.md`, reasons included.
2. Put one line in `CLAUDE.md` / `AGENTS.md` that says to read it before any UI work and to run the gate after.
3. Copy `scripts/undefault.py` and `scripts/tells.py` into the project, because teammates and CI do not have this skill. Declare the system in `.undefault.json` (allowed stock classes, spacing steps, retired classes, elements that have a component); the gate cannot know these by itself.
4. `undefault.py freeze <src>` records today's off-system values. `undefault.py gate <src>` then fails on any new one and says what to use instead. Plant one drift of each kind to prove that it does. Wire it into CI or a hook if the user agrees.

Stop for the owner's confirmation between proposing a system and migrating a codebase to it. Repair plain defects in existing screens straight away.

## Report

Lead with the result in a sentence or two. Then:

- **Findings**, grouped by consequence: hurts use, access or trust; defaults nobody chose; craft. Give each a location, what it causes and the change. No score: a number out of 100 has no source and invites gaming.
- **For you to decide**: content concerns you left untouched, with a suggestion for each.
- **Kept on purpose**, with the reason: also what the old page did well.
- **Not verified**: anything you could not render, click or confirm.

For an audit, stop there. Cap it at what matters: ten findings someone will fix beat forty they will skim.

## Reference files

| File | Read it when |
|---|---|
| `scripts/look.py` | Seeing a page: every width in one command, states after a click, and what it has in common with earlier pages |
| `references/now.md` | Every Remake and Build, before drawing: how to look at current products, what the systems do today, what is getting old. Dated |
| `references/judged.md`, `assets/judged/` | The same moment: pages a designer accepted or refused, side by side, with the reason |
| `references/tells.md` | Checking a screen. IDs match the scanner's output. Generated from `scripts/tells.py` |
| `references/modern.md` | Any Remake: keep the information, choose style, layout and components again |
| `references/passes.md` | Any Remake or Build, or when the user asks for alignment, type order or a UI that explains itself |
| `references/style-airy.md` | The Remake uses Airy: the screen should make an impression |
| `references/style-calm.md` | The Remake uses Calm: forms, reading, daily lists, conservative clients |
| `references/style-console.md` | The Remake uses Console: support and operations desks, approvals, monitoring |
| `references/composition.md` | Any Build, and the second look after rendering |
| `references/mobile.md` | Any iOS, Android, React Native, Flutter or phone-first screen |
| `references/app-finish.md` | The same screens, before drawing: materials, light, type sizes, parts, pictures. Also the phone width of a website |
| `assets/app-kit.css`, `assets/app-icons.svg` | Building a phone app: surfaces, glass tab bar, rows, tiles, switch, picker, sheet; 90 icons as line and solid |
| `references/direction.md` | Designing or redesigning a persuade surface |
| `references/ai-product.md` | Any app, dashboard or agent interface |
| `references/craft.md` | Setting type, space, radius, motion, states or Chinese typography |
| `references/system.md` | Creating or enforcing a design system |
| `references/open-parts.md` | You need icons, avatars, a palette, a running state or agent components |
| `references/sources.md` | Someone asks where a rule came from, or two rules conflict |
