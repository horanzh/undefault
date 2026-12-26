# Tells

Generated from `scripts/tells.py` by `undefault.py docs`. Edit that file, not this one.

Registry reviewed 2026-12-25. A tell shows a default nobody chose. It does not prove that a model made the page, and the brief outranks every line here.

**Wave:** 1 the original median, 2 the tasteful escape that became the next median, 3 what appears once 1 and 2 are banned, – a lasting defect or habit. **Found by:** `scan` in source, `eyes` in the render. **Weight:** must (use, access, trust), default (unchosen), craft.

## Colour

| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |
|---|---|---|---|---|---|---|
| C1 | **Purple-to-blue gradient.** Indigo, violet or purple blending into blue or pink on a hero, button or backdrop. | 1 | default | scan | One flat colour with a job. If a gradient earns its place, stay inside one hue or use the brand's own two colours. | The brand already owns purple. |
| C2 | **Stock indigo or violet accent.** Tailwind's indigo-500 or violet-600 (or their hex values) as the primary action. | 1 | default | scan | Take the accent from the brand, product or subject, and give it one job: action, selection or status. | Found in an existing brand file. |
| C3 | **Gradient text.** A headline filled with a gradient through background-clip. | 1 | default | scan | Solid ink. Emphasise with size, weight or a line break. | A running-state shimmer on live text (an agent working) that stops when the state ends. |
| C4 | **Cream page, often with clay accent and serif.** Warm off-white ground near #F4F1EA, usually with a terracotta accent and a high-contrast serif. | 2 | default | scan | Derive the ground from the subject. If warmth is right, move at least the accent and the display face off this cluster. | Paper, flour, linen or an existing brand really is the subject. |
| C5 | **Near-black page with one neon accent.** #0a0a0a-style ground with a single lime, acid green or vermilion signal. | 2 | default | scan | Go dark because of where and when people use it, then build a dark palette with real surface steps. | Night use, monitoring walls, media tools. |
| C6 | **One flat vivid colour floods the first screen.** Hero filled with one saturated yellow, pink or sky blue, heavy sans headline at left, white sections after. Marketing pages. **Watch:** thin evidence, ask first. | 3 | default | scan | Ask whether a company in another industry could wear the same colour. Take it from something the product owns and let it carry meaning further down. | The colour is the brand's. |
| C7 | **Navy or slate as 'serious'.** slate-900 or #0f172a ground because the product is B2B, finance or security. | 2 | default | scan | Choose the dark from the product's world, or use a light ground. | Existing brand. |
| C8 | **One hue doing every job.** Ground, ink, muted text and accent all sit in one hue family, so no colour carries information. | 2 | craft | eyes | Keep neutrals neutral. Give a second hue a second meaning, or use no second hue at all. |  |
| C9 | **Blurred orbs and glow blobs.** Large blurred circles behind a hero, card or prompt box. | 1 | default | scan | Remove. Depth can come from the product screen, a photograph or a real surface step. |  |
| C10 | **Coloured glow shadow.** shadow-indigo-500/50, or a zero-offset coloured halo. | 1 | default | scan | Shadow means elevation: neutral, offset, soft. Use a border or surface step otherwise. |  |

## Type

| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |
|---|---|---|---|---|---|---|
| T1 | **One default face and nothing else.** Inter, Geist, Roboto, Arial or the system stack is the only voice on a marketing page. Marketing pages. | 1 | default | scan | Choose a face for this brief and load it. One family is enough if its scale does the work. | Product UI: a familiar, well-set sans is a good choice there. |
| T2 | **The replacement-font shortlist.** Space Grotesk, Instrument Serif, Fraunces, Playfair Display, Syne, Sora or DM Serif as the only sign of design. | 2 | default | scan | Search from the subject (signage, packaging, manuals, a foundry specimen), not from a list of approved alternatives. | The brand already uses it. |
| T3 | **One accented word in the headline.** A single word in italic, a serif, another colour or a highlight. Marketing pages. | 2 | default | scan | Set the whole headline one way. Use the line break for rhythm. | A name or a real figure that must stand out. |
| T4 | **Tracked-caps eyebrow.** Small uppercase, letter-spaced label above headings. | 2 | default | scan | Delete it. If it holds information the heading lacks, set it in sentence case in the body face. | Table heads or a brand's established label style. |
| T5 | **Monospace as costume.** Mono on labels, dates, buttons or captions to look technical. | 2 | craft | scan | Mono for code, commands, IDs. Use tabular-nums for figures. |  |
| T6 | **Font named but never loaded.** The stylesheet names a face that no @font-face, link or import ships, so visitors see the fallback. | – | must | scan | Load the font (check its licence) or choose one that is already there. Confirm in the render. |  |

## Layout

| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |
|---|---|---|---|---|---|---|
| L1 | **Badge, centred headline, two buttons.** Pill badge, centred H1, centred subhead, primary plus ghost button. Marketing pages. | 1 | default | eyes | Open with the most characteristic real thing: the product doing its job, an example, a claim worth reading. | Centring alone is fine. |
| L2 | **Icon in a tinted square, repeated.** Three or six equal cards, each with an icon chip, a title and a line of text. | 1 | default | scan | Show one capability large and let the rest be a list, a table or prose. Drop the chip. |  |
| L3 | **The template section order.** Hero, logos, features, how it works, testimonials, pricing, FAQ, CTA, whatever the product is. Marketing pages. | 1 | default | scan | List the questions this buyer needs answered, in order. One section per question, cut the rest. |  |
| L4 | **Round-number stat strip.** 10,000+ users, 99.9% uptime, 4.9 stars in a row, or a huge number as the hero. | 1 | default | scan | One true, specific, sourced figure, or none. | The number is the product (status page, price). |
| L5 | **Decorative 01 / 02 / 03.** Numbers on things that have no order. | 2 | default | scan | Delete the numbers. Number real steps only. | Steps, rankings, citations. |
| L6 | **Grid or dot backdrop.** Faint 1px grid or dots fading out behind the hero. | 1 | default | scan | Plain ground, unless the product lives on a grid. Then draw the real one with its units. | Canvas and map tools. |
| L7 | **Cards inside cards.** Boxes nested two or three deep. | – | craft | eyes | One level of containment. Group with space, alignment and type. |  |
| L8 | **Bento by reflex.** Mixed tiles whose sizes do not match their importance. Marketing pages. | 2 | craft | eyes | Keep it only when size encodes priority. |  |

## Components

| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |
|---|---|---|---|---|---|---|
| K1 | **Component library as installed.** shadcn, MUI or similar with the stock radius, neutral ramp and primary. | 1 | default | scan | Theme the tokens first (ground, ink, accent, radius, type), then the two or three components people touch most. |  |
| K2 | **Same radius and shadow on every surface.** rounded-2xl shadow-lg everywhere. | 1 | craft | scan | Radius follows nesting and size; shadow only for things that float. |  |
| K3 | **Glass by reflex.** Frosted, translucent cards and panels with nothing meaningful behind them. | 1 | default | scan | Solid surface. Keep blur where content really scrolls underneath. | Sticky bars, overlays on media. |
| K4 | **Coloured stripe down one edge.** A thick coloured bar on the left or top of a rounded card. | 1 | default | scan | Remove it. If it marks a state, use an icon or label the reader can name. | Blockquotes, a code diff, a real alert. |
| K5 | **Every button is a pill.** Fully rounded buttons while nothing else in the system is round. | 2 | craft | scan | Take the button radius from the same scale as inputs. | A round brand; filters and tags. |
| K6 | **Status dot or badge with no state behind it.** Pulsing dot beside 'Live' or 'Now in beta'; a badge on every row. | 1 | default | scan | Render it from a real condition, and mark the exception rather than the normal case. | Bound to live data. |
| K7 | **Effect-library pieces as shipped.** Spotlight, beams, meteors, border beam, marquee, number ticker. | 1 | default | scan | Cut, or animate the product's own data instead. |  |
| K8 | **Emoji as icons.** Emoji in headings, navigation, buttons or feature lists. | 1 | default | scan | One icon set, one stroke weight, or no icon. | User content and genuinely casual messages. |
| K9 | **Sparkles mean AI.** A sparkle icon or emoji on every AI feature. | 1 | default | scan | Name the action ('Summarise', 'Draft reply'). Pick an icon for the task, or none. |  |
| K10 | **Small 'View' button at the end of each row.** Only the button opens the row. Product UI. | – | craft | eyes | Make the row the target: stretch the link on the item's name, keep other controls above it, end with a chevron. |  |
| K11 | **Dialog opens a dialog.** Modal on modal, then a confirmation. Product UI. | – | craft | eyes | Do the side task inline, as a step, or on a page. |  |

## Motion

| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |
|---|---|---|---|---|---|---|
| M1 | **Everything fades up on scroll.** The same opacity-and-rise reveal on each section. | 1 | default | scan | Show content in place. Spend motion once, where it explains something. |  |
| M2 | **transition: all.** Transitions that catch every property. | – | craft | scan | Name the properties, usually transform, opacity, background-color. |  |
| M3 | **Every card lifts on hover.** Cards rise or grow whether or not they can be clicked. | 1 | default | scan | Hover response only on things that act, and let it say what will happen. |  |
| M4 | **Bounce on interface motion.** Overshooting dialogs and buttons. | 1 | craft | scan | Ease out without overshoot. Springs belong to things people drag. | Playful brands. |
| M5 | **Motion ignores reduced-motion.** Keyframes or a motion library with no reduced-motion path. | – | must | scan | Add a prefers-reduced-motion rule or MotionConfig reducedMotion="user". |  |

## Words

| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |
|---|---|---|---|---|---|---|
| W1 | **Slogan vocabulary.** Seamless, elevate, unleash, supercharge, all-in-one; 赋能, 一站式, 重新定义, 释放潜力. | 1 | default | scan | Say what it does, for whom, in the product's own nouns. |  |
| W2 | **Arrow glued to a label.** 'Get started →' on links and buttons. | 2 | default | scan | Drop the glyph. | Leaving the site, or next and previous controls. |
| W3 | **Facts strung on middle dots.** '12 items · Updated 2m ago · Beta'. | 2 | craft | scan | Keep the fact someone acts on. Separate two real facts with space. |  |
| W4 | **Proof nobody can check.** 'Trusted by 10,000+ teams', five-star rows, quotes signed 'Sarah K.'. | – | must | scan | Named customers with permission, a linked source, or nothing. Never write a replacement claim. |  |
| W5 | **Buttons that name nothing.** Get started, Learn more, Submit; 立即开始, 了解更多, 立即体验. Toasts that say only 操作成功. | 1 | craft | scan | Name the result: 'Import a CSV', '查看定价'. Keep the verb through the flow, toast included. |  |
| W6 | **Error that explains nothing.** 'Something went wrong', 'Oops!', 出错了请稍后再试. | – | must | scan | What failed, whether work was kept, and the next action, placed where it can be fixed. |  |
| W7 | **Text that narrates the screen.** A subtitle under every heading, helper text that repeats the label, notes about how the UI works. | 1 | default | eyes | Delete. Keep a sentence only if someone would act wrongly without it. |  |
| W8 | **Sample data from the starter.** John Doe, Acme Inc, lorem ipsum, 张三, 示例公司; every row '2 hours ago'; round figures. | 1 | default | scan | Use one coherent, clearly labelled scenario with uneven numbers and long names, or real data. | Tests and fixtures. |

## Chinese and mixed script

| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |
|---|---|---|---|---|---|---|
| Z1 | **Chinese text with a Latin-only font stack.** Chinese copy falls to whatever the device picks, so weight and height change per machine. | – | must | scan | Latin family first, then named CJK families (PingFang SC, Noto Sans SC, Microsoft YaHei), then the generic. |  |
| Z2 | **Latin display tricks on Chinese.** Italic, negative tracking or line-height near 1 applied to Chinese headings. | – | craft | scan | No synthetic italic, tracking 0 or slightly open, headings at 1.2 to 1.35. Break lines by meaning. |  |
| Z3 | **Half-width punctuation inside Chinese.** 汉字 followed directly by , ; : ? or ! | – | craft | scan | Full-width punctuation in Chinese sentences. |  |

## Product UI

| ID | Tell | Wave | Weight | Found by | Do instead | Keep when |
|---|---|---|---|---|---|---|
| P1 | **Four equal KPI cards.** Big number, '+20.1% from last month', a small chart, four times. Product UI. | 1 | default | scan | Give the figure this screen exists for the most room, with its target or cohort. Others become a line or a table. |  |
| P2 | **Greeting instead of work.** 'Welcome back, Sam' above the thing they came for. Product UI. | 1 | craft | scan | Start with the work: what changed, what waits, where they stopped. |  |
| P3 | **Every module a dashboard could have.** Insights banner, checklist, tips, activity, quick actions and upgrade box on one screen. Product UI. | 1 | default | eyes | Name the question people open it to answer. Build the first screen around that. |  |
| P4 | **A chat box standing in for a product.** Centred 'How can I help you today?', a prompt box and four suggestion chips. Product UI. | 2 | default | scan | Show the object being worked on, its state and the next decision. Chat is one input to it. | The product is general chat. |
| P5 | **Only the happy path is designed.** No empty, loading, error, partial, stopped, long-text or permission state. Product UI. | – | must | eyes | Draw the states from references/ai-product.md before polishing the default one. |  |
| P6 | **Focus ring removed.** outline: none with no visible replacement. | – | must | scan | A visible :focus-visible style on every control, at least 3:1 against what surrounds it. |  |
| P7 | **Generator or starter leftovers.** 'Create Next App', 'Vite + React', builder taggers, starter logos. | – | must | scan | Real title, description, favicon and share image. Delete the starter files. |  |

## Retired advice

Rules that used to circulate. Do not add them back.

| Advice | In use | Why it was dropped |
|---|---|---|
| Ban Inter everywhere | 2025-12 to 2026-06 | Banning one face made models rotate through the next few (T2). Now judged by surface: fine in product UI, a missed choice on a marketing page (T1). |
| Swap white for warm cream | 2026 H1 | It became the second default (C4). |
| Add grain, mesh gradients and layered texture for atmosphere | 2025-12 to 2026-06 | In the first widely copied design skill, removed from its later revisions. Texture needs a reason in the subject. |
| Pick a style from a menu, or a palette from the product category | 2026 H1 | The menu entry becomes the default: 'AI product' maps to violet, 'finance' to navy. Derive from the subject instead. |
| Score the page out of 10 or 100 | 2026 | Thresholds had no source and invited gaming. Findings are grouped by consequence instead. |
| Always use 1px borders / always use 0.5px borders | 2026 | Both rules circulate. What matters is one hairline value, checked on a 1x display. |
