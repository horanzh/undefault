"""The tell registry: the single source for the scanner and for references/tells.md.

Every tell is dated because defaults move with the model. `gen` is the wave it belongs to:
1 = the original median (purple gradient, Inter, three icon cards)
2 = the "tasteful" escape that became the next median (cream, serif, mono caps)
3 = what models reach for once 1 and 2 are banned (flat vivid hero)
0 = not a fashion: a defect or a habit that stays wrong

`status`: active, watch (new or thin evidence: ask, do not assert), retired (kept so nobody re-adds it).
`sev`: must (hurts use, access or trust), default (nobody chose it), craft (polish).
`where`: any, persuade (marketing), operate (product UI).
`find`: list of (regex, minimum hits across the scan). Empty means it needs eyes, not regex.
`kind`: ui (markup, styles, scripts) or copy (also reads i18n JSON). `probe` names a function in undefault.py.

After editing: run `undefault.py docs` to regenerate references/tells.md, then the tests.
"""

REVIEWED = "2026-12-25"

T = []


def tell(id, name, gen, sev, signal, fix, keep="", find=(), where="any", kind="ui",
         status="active", probe=None):
    T.append(dict(id=id, name=name, gen=gen, sev=sev, signal=signal, fix=fix, keep=keep,
                  find=list(find), where=where, kind=kind, status=status, probe=probe))


# ---------------------------------------------------------------- colour
tell("C1", "Purple-to-blue gradient", 1, "default",
     "Indigo, violet or purple blending into blue or pink on a hero, button or backdrop.",
     "One flat colour with a job. If a gradient earns its place, stay inside one hue or use the brand's own two colours.",
     "The brand already owns purple.",
     [(r"\b(?:from|via)-(?:indigo|violet|purple|fuchsia)-\d{2,3}\b", 1)], probe="purple_gradient")
tell("C2", "Stock indigo or violet accent", 1, "default",
     "Tailwind's indigo-500 or violet-600 (or their hex values) as the primary action.",
     "Take the accent from the brand, product or subject, and give it one job: action, selection or status.",
     "Found in an existing brand file.",
     [(r"\b(?:bg|text|border|ring)-(?:indigo|violet|purple)-(?:500|600|700)\b|#(?:6366f1|4f46e5|8b5cf6|7c3aed)\b", 1)])
tell("C3", "Gradient text", 1, "default",
     "A headline filled with a gradient through background-clip.",
     "Solid ink. Emphasise with size, weight or a line break.",
     "A running-state shimmer on live text (an agent working) that stops when the state ends.",
     [(r"\bbg-clip-text\b|background-clip\s*:\s*text", 1)])
tell("C4", "Cream page, often with clay accent and serif", 2, "default",
     "Warm off-white ground near #F4F1EA, usually with a terracotta accent and a high-contrast serif.",
     "Derive the ground from the subject. If warmth is right, move at least the accent and the display face off this cluster.",
     "Paper, flour, linen or an existing brand really is the subject.", probe="cream_ground")
tell("C5", "Near-black page with one neon accent", 2, "default",
     "#0a0a0a-style ground with a single lime, acid green or vermilion signal.",
     "Go dark because of where and when people use it, then build a dark palette with real surface steps.",
     "Night use, monitoring walls, media tools.", probe="neon_on_black")
tell("C6", "One flat vivid colour floods the first screen", 3, "default",
     "Hero filled with one saturated yellow, pink or sky blue, heavy sans headline at left, white sections after.",
     "Ask whether a company in another industry could wear the same colour. Take it from something the product owns and let it carry meaning further down.",
     "The colour is the brand's.", where="persuade", status="watch", probe="vivid_ground")
tell("C7", "Navy or slate as 'serious'", 2, "default",
     "slate-900 or #0f172a ground because the product is B2B, finance or security.",
     "Choose the dark from the product's world, or use a light ground.",
     "Existing brand.", probe="navy_ground")
tell("C8", "One hue doing every job", 2, "craft",
     "Ground, ink, muted text and accent all sit in one hue family, so no colour carries information.",
     "Keep neutrals neutral. Give a second hue a second meaning, or use no second hue at all.")
tell("C9", "Blurred orbs and glow blobs", 1, "default",
     "Large blurred circles behind a hero, card or prompt box.",
     "Remove. Depth can come from the product screen, a photograph or a real surface step.",
     "", [(r"\bblur-(?:2xl|3xl)\b|filter\s*:\s*blur\(\s*(?:[4-9]\d|\d{3,})px", 1)])
tell("C10", "Coloured glow shadow", 1, "default",
     "shadow-indigo-500/50, or a zero-offset coloured halo.",
     "Shadow means elevation: neutral, offset, soft. Use a border or surface step otherwise.",
     "", [(r"\bshadow-(?:indigo|violet|purple|blue|cyan|pink|fuchsia|emerald)-\d{3}\b|box-shadow\s*:\s*0\s+0\s+\d{2,}px\s+(?:rgba?\((?!0\s*,\s*0\s*,\s*0)|#(?!0{3}))", 1)])

# ---------------------------------------------------------------- type
tell("T1", "One default face and nothing else", 1, "default",
     "Inter, Geist, Roboto, Arial or the system stack is the only voice on a marketing page.",
     "Choose a face for this brief and load it. One family is enough if its scale does the work.",
     "Product UI: a familiar, well-set sans is a good choice there.", where="persuade", probe="only_default_font")
tell("T2", "The replacement-font shortlist", 2, "default",
     "Space Grotesk, Instrument Serif, Fraunces, Playfair Display, Syne, Sora or DM Serif as the only sign of design.",
     "Search from the subject (signage, packaging, manuals, a foundry specimen), not from a list of approved alternatives.",
     "The brand already uses it.",
     [(r"Space[ _+]Grotesk|Instrument[ _+]Serif|\bFraunces\b|Playfair(?:[ _+]Display)?|\bSyne\b|\bSora\b|DM[ _+]Serif", 1)])
tell("T3", "One accented word in the headline", 2, "default",
     "A single word in italic, a serif, another colour or a highlight.",
     "Set the whole headline one way. Use the line break for rhythm.",
     "A name or a real figure that must stand out.", where="persuade",
     find=[(r"<h1\b[^>]*>(?:(?!</h1>)[\s\S]){0,400}?<(?:em|i|mark)\b|<h1\b[^>]*>(?:(?!</h1>)[\s\S]){0,400}?<span\b[^>]*(?:italic|text-(?:primary|transparent|indigo|violet|blue|orange|emerald)|accent|highlight)", 1)])
tell("T4", "Tracked-caps eyebrow", 2, "default",
     "Small uppercase, letter-spaced label above headings.",
     "Delete it. If it holds information the heading lacks, set it in sentence case in the body face.",
     "Table heads or a brand's established label style.", probe="eyebrow")
tell("T5", "Monospace as costume", 2, "craft",
     "Mono on labels, dates, buttons or captions to look technical.",
     "Mono for code, commands, IDs. Use tabular-nums for figures.",
     "", [(r"\bfont-mono\b", 6)])
tell("T6", "Font named but never loaded", 0, "must",
     "The stylesheet names a face that no @font-face, link or import ships, so visitors see the fallback.",
     "Load the font (check its licence) or choose one that is already there. Confirm in the render.", probe="font_not_loaded")

# ---------------------------------------------------------------- layout
tell("L1", "Badge, centred headline, two buttons", 1, "default",
     "Pill badge, centred H1, centred subhead, primary plus ghost button.",
     "Open with the most characteristic real thing: the product doing its job, an example, a claim worth reading.",
     "Centring alone is fine.", where="persuade")
tell("L2", "Icon in a tinted square, repeated", 1, "default",
     "Three or six equal cards, each with an icon chip, a title and a line of text.",
     "Show one capability large and let the rest be a list, a table or prose. Drop the chip.",
     "", [(r"\b(?:h|w|size)-(?:10|12|14)\b[^\"'`]*\brounded-(?:lg|xl|2xl|full)\b[^\"'`]*\bbg-[\w-]+/(?:5|10|15|20)\b", 3)])
tell("L3", "The template section order", 1, "default",
     "Hero, logos, features, how it works, testimonials, pricing, FAQ, CTA, whatever the product is.",
     "List the questions this buyer needs answered, in order. One section per question, cut the rest.",
     "", where="persuade", probe="section_waterfall")
tell("L4", "Round-number stat strip", 1, "default",
     "10,000+ users, 99.9% uptime, 4.9 stars in a row, or a huge number as the hero.",
     "One true, specific, sourced figure, or none.",
     "The number is the product (status page, price).",
     [(r"(?<![\d.])(?:10,?000|50,?000|100,?000|1M|10M)\+|(?<![\d.])99\.9+%|(?<![\d.])4\.9\s*(?:/\s*5|★|stars?)|万\+?\s*(?:用户|团队|企业)", 1)], kind="copy")
tell("L5", "Decorative 01 / 02 / 03", 2, "default",
     "Numbers on things that have no order.",
     "Delete the numbers. Number real steps only.",
     "Steps, rankings, citations.", [(r">\s*0[1-9]\s*[./]?\s*<", 3)])
tell("L6", "Grid or dot backdrop", 1, "default",
     "Faint 1px grid or dots fading out behind the hero.",
     "Plain ground, unless the product lives on a grid. Then draw the real one with its units.",
     "Canvas and map tools.",
     [(r"(?:linear|radial)-gradient\([^;]{0,80}\b1px\s*,\s*transparent\s+(?:1px|0)|\bbg-(?:grid|dot)s?(?:-|\b)|\b(?:DotPattern|GridPattern)\b", 1)])
tell("L7", "Cards inside cards", 0, "craft",
     "Boxes nested two or three deep.",
     "One level of containment. Group with space, alignment and type.")
tell("L8", "Bento by reflex", 2, "craft",
     "Mixed tiles whose sizes do not match their importance.",
     "Keep it only when size encodes priority.", where="persuade")

# ---------------------------------------------------------------- components
tell("K1", "Component library as installed", 1, "default",
     "shadcn, MUI or similar with the stock radius, neutral ramp and primary.",
     "Theme the tokens first (ground, ink, accent, radius, type), then the two or three components people touch most.",
     "", probe="stock_shadcn")
tell("K2", "Same radius and shadow on every surface", 1, "craft",
     "rounded-2xl shadow-lg everywhere.",
     "Radius follows nesting and size; shadow only for things that float.",
     "", [(r"\brounded-(?:xl|2xl|3xl)\b[^\"'`]*\bshadow(?:-(?:sm|md|lg|xl|2xl))?\b", 6)])
tell("K3", "Glass by reflex", 1, "default",
     "Frosted, translucent cards and panels with nothing meaningful behind them.",
     "Solid surface. Keep blur where content really scrolls underneath.",
     "Sticky bars, overlays on media.", probe="glass")
tell("K4", "Coloured stripe down one edge", 1, "default",
     "A thick coloured bar on the left or top of a rounded card.",
     "Remove it. If it marks a state, use an icon or label the reader can name.",
     "Blockquotes, a code diff, a real alert.",
     [(r"\bborder-(?:l|t)-(?:2|4|8)\b|border-(?:left|top)\s*:\s*[3-9]px\s+solid|\bborder-left-width\s*:\s*[3-9]px", 1)])
tell("K5", "Every button is a pill", 2, "craft",
     "Fully rounded buttons while nothing else in the system is round.",
     "Take the button radius from the same scale as inputs.",
     "A round brand; filters and tags.",
     [(r"<(?:button|Button|a)\b[^>]{0,300}\brounded-full\b", 4),
      (r"\.(?:btn|button|cta)[\w-]*[^{}]*\{[^}]*border-radius\s*:\s*(?:\d{3,}px|\d{2,}rem|100v[wh])", 1)])
tell("K6", "Status dot or badge with no state behind it", 1, "default",
     "Pulsing dot beside 'Live' or 'Now in beta'; a badge on every row.",
     "Render it from a real condition, and mark the exception rather than the normal case.",
     "Bound to live data.", [(r"\banimate-(?:ping|pulse)\b[^\"'`]*\brounded-full\b|\brounded-full\b[^\"'`]*\banimate-(?:ping|pulse)\b", 1),
      (r"\.[\w-]*(?:dot|live|status|badge|pill)[\w-]*\s*\{[^}]*animation\s*:[^;}]*infinite", 1)])
tell("K7", "Effect-library pieces as shipped", 1, "default",
     "Spotlight, beams, meteors, border beam, marquee, number ticker.",
     "Cut, or animate the product's own data instead.",
     "", [(r"\b(?:BorderBeam|BackgroundBeams|AnimatedBeam|ShimmerButton|NumberTicker|SparklesCore|Meteors|AuroraBackground|LampContainer|Spotlight)\b", 1)])
tell("K8", "Emoji as icons", 1, "default",
     "Emoji in headings, navigation, buttons or feature lists.",
     "One icon set, one stroke weight, or no icon.",
     "User content and genuinely casual messages.",
     [(r"<(?:h[1-6]|button|Button|li|span|div|a)\b[^>]*>\s*(?:[\U0001F300-\U0001FAFF]|[\u2600-\u27BF]\uFE0F)", 2)])
tell("K9", "Sparkles mean AI", 1, "default",
     "A sparkle icon or emoji on every AI feature.",
     "Name the action ('Summarise', 'Draft reply'). Pick an icon for the task, or none.",
     "", [(r"<Sparkles?\b|\u2728", 1)])
tell("K10", "Small 'View' button at the end of each row", 0, "craft",
     "Only the button opens the row.",
     "Make the row the target: stretch the link on the item's name, keep other controls above it, end with a chevron.", where="operate")
tell("K11", "Dialog opens a dialog", 0, "craft",
     "Modal on modal, then a confirmation.",
     "Do the side task inline, as a step, or on a page.", where="operate")

# ---------------------------------------------------------------- motion
tell("M1", "Everything fades up on scroll", 1, "default",
     "The same opacity-and-rise reveal on each section.",
     "Show content in place. Spend motion once, where it explains something.",
     "", [(r"\bwhileInView\b|data-aos=|\bfade-?in-?up\b", 3)])
tell("M2", "transition: all", 0, "craft",
     "Transitions that catch every property.",
     "Name the properties, usually transform, opacity, background-color.",
     "", [(r"\btransition-all\b|transition\s*:\s*all\b", 1)])
tell("M3", "Every card lifts on hover", 1, "default",
     "Cards rise or grow whether or not they can be clicked.",
     "Hover response only on things that act, and let it say what will happen.",
     "", [(r"\bhover:-translate-y-|\bhover:scale-1\d\d|:hover\s*\{[^}]*translateY\(-", 2),
      (r"\.[\w-]*(?:card|tile|panel)[\w-]*:hover\s*\{[^}]*(?:translateY\(-|scale\(1\.)", 1)])
tell("M4", "Bounce on interface motion", 1, "craft",
     "Overshooting dialogs and buttons.",
     "Ease out without overshoot. Springs belong to things people drag.",
     "Playful brands.", [(r"\banimate-bounce\b|cubic-bezier\([^)]*,\s*1\.[1-9]", 1)])
tell("M5", "Motion ignores reduced-motion", 0, "must",
     "Keyframes or a motion library with no reduced-motion path.",
     "Add a prefers-reduced-motion rule or MotionConfig reducedMotion=\"user\".", probe="no_reduced_motion")

# ---------------------------------------------------------------- words
tell("W1", "Slogan vocabulary", 1, "default",
     "Seamless, elevate, unleash, supercharge, all-in-one; 赋能, 一站式, 重新定义, 释放潜力.",
     "Say what it does, for whom, in the product's own nouns.",
     "", [(r"\b(?:seamless(?:ly)?|elevate your|unleash|supercharge|unlock (?:the|your)|all-in-one|next-gen(?:eration)?|cutting-edge|game-chang\w+|effortless(?:ly)?|reimagin\w+)\b|赋能|一站式|重新定义|释放[^<\n]{0,6}潜[能力]|开启[^<\n]{0,8}新(?:时代|篇章|体验)|触手可及", 1)], kind="copy")
tell("W2", "Arrow glued to a label", 2, "default",
     "'Get started →' on links and buttons.",
     "Drop the glyph.",
     "Leaving the site, or next and previous controls.",
     [(r"(?:→|&rarr;|-&gt;)\s*(?:</span>\s*)?</(?:a|button|Link|Button)>", 1)])
tell("W3", "Facts strung on middle dots", 2, "craft",
     "'12 items · Updated 2m ago · Beta'.",
     "Keep the fact someone acts on. Separate two real facts with space.",
     "", [(r">[^<>{}\n]{1,60}\s·\s[^<>{}\n]{1,60}\s·\s[^<>{}\n]{1,60}<", 2)], kind="copy")
tell("W4", "Proof nobody can check", 0, "must",
     "'Trusted by 10,000+ teams', five-star rows, quotes signed 'Sarah K.'.",
     "Named customers with permission, a linked source, or nothing. Never write a replacement claim.",
     "", [(r"(?:trusted|loved|used) by (?:over |more than )?[\d,]+\+?|join [\d,]+\+?\s*\w+|(?:超过|已有|累计|加入|服务)\s*[\d,.]+\s*[万千]?\+?\s*(?:用户|团队|企业|客户)", 1)], kind="copy")
tell("W5", "Buttons that name nothing", 1, "craft",
     "Get started, Learn more, Submit; 立即开始, 了解更多, 立即体验. Toasts that say only 操作成功.",
     "Name the result: 'Import a CSV', '查看定价'. Keep the verb through the flow, toast included.",
     "", [(r">\s*(?:Get started|Learn more|Submit|Click here|Explore more|立即开始|了解更多|立即体验|点击这里)\s*(?:→|&rarr;)?\s*<", 2),
      (r"(?:操作|提交|处理)成功", 1)], kind="copy")
tell("W6", "Error that explains nothing", 0, "must",
     "'Something went wrong', 'Oops!', 出错了请稍后再试.",
     "What failed, whether work was kept, and the next action, placed where it can be fixed.",
     "", [(r"something went wrong|\boops\b|an error occurred|出错了|操作失败，?请(?:稍后|重)|系统繁忙", 1)], kind="copy")
tell("W7", "Text that narrates the screen", 1, "default",
     "A subtitle under every heading, helper text that repeats the label, notes about how the UI works.",
     "Delete. Keep a sentence only if someone would act wrongly without it.")
tell("W8", "Sample data from the starter", 1, "default",
     "John Doe, Acme Inc, lorem ipsum, 张三, 示例公司; every row '2 hours ago'; round figures.",
     "Use one coherent, clearly labelled scenario with uneven numbers and long names, or real data.",
     "Tests and fixtures.", [(r"\b(?:John|Jane) Doe\b|\bAcme(?: Inc| Corp)?\b|lorem ipsum|张三|李四|示例公司|某某公司", 1)], kind="copy")

# ---------------------------------------------------------------- Chinese and mixed-script
tell("Z1", "Chinese text with a Latin-only font stack", 0, "must",
     "Chinese copy falls to whatever the device picks, so weight and height change per machine.",
     "Latin family first, then named CJK families (PingFang SC, Noto Sans SC, Microsoft YaHei), then the generic.",
     "", probe="cjk_stack")
tell("Z2", "Latin display tricks on Chinese", 0, "craft",
     "Italic, negative tracking or line-height near 1 applied to Chinese headings.",
     "No synthetic italic, tracking 0 or slightly open, headings at 1.2 to 1.35. Break lines by meaning.",
     "", probe="cjk_tricks")
tell("Z3", "Half-width punctuation inside Chinese", 0, "craft",
     "汉字 followed directly by , ; : ? or !",
     "Full-width punctuation in Chinese sentences.",
     "", [(r"[\u4e00-\u9fff][,;:?!](?=\s*[\u4e00-\u9fff])", 2)], kind="copy")

# ---------------------------------------------------------------- product UI
tell("P1", "Four equal KPI cards", 1, "default",
     "Big number, '+20.1% from last month', a small chart, four times.",
     "Give the figure this screen exists for the most room, with its target or cohort. Others become a line or a table.",
     "", [(r"from last (?:month|week|year)|vs\.? last (?:month|week|year)|较上(?:月|周|年)|环比", 3)], where="operate", kind="copy")
tell("P2", "Greeting instead of work", 1, "craft",
     "'Welcome back, Sam' above the thing they came for.",
     "Start with the work: what changed, what waits, where they stopped.",
     "", [(r"welcome back|good (?:morning|afternoon|evening),|欢迎回来|早上好|下午好|晚上好", 1)], where="operate", kind="copy")
tell("P3", "Every module a dashboard could have", 1, "default",
     "Insights banner, checklist, tips, activity, quick actions and upgrade box on one screen.",
     "Name the question people open it to answer. Build the first screen around that.", where="operate")
tell("P4", "A chat box standing in for a product", 2, "default",
     "Centred 'How can I help you today?', a prompt box and four suggestion chips.",
     "Show the object being worked on, its state and the next decision. Chat is one input to it.",
     "The product is general chat.",
     [(r"(?:how|what) can I help(?: you)?|what would you like to (?:do|build|create)|有什么可以帮|今天想(?:做|聊|创建)", 1)], where="operate", kind="copy")
tell("P5", "Only the happy path is designed", 0, "must",
     "No empty, loading, error, partial, stopped, long-text or permission state.",
     "Draw the states from references/ai-product.md before polishing the default one.", where="operate")
tell("P6", "Focus ring removed", 0, "must",
     "outline: none with no visible replacement.",
     "A visible :focus-visible style on every control, at least 3:1 against what surrounds it.",
     "", probe="focus_removed")
tell("P7", "Generator or starter leftovers", 0, "must",
     "'Create Next App', 'Vite + React', builder taggers, starter logos.",
     "Real title, description, favicon and share image. Delete the starter files.",
     "", [(r"Create Next App|Vite \+ React|lovable-tagger|gpt-engineer|Get started by editing|/(?:next|vercel|vite)\.svg\b", 1)])

# ---------------------------------------------------------------- retired: do not re-add
RETIRED = [
    ("Ban Inter everywhere", "2025-12 to 2026-06",
     "Banning one face made models rotate through the next few (T2). Now judged by surface: fine in product UI, a missed choice on a marketing page (T1)."),
    ("Swap white for warm cream", "2026 H1",
     "It became the second default (C4)."),
    ("Add grain, mesh gradients and layered texture for atmosphere", "2025-12 to 2026-06",
     "In the first widely copied design skill, removed from its later revisions. Texture needs a reason in the subject."),
    ("Pick a style from a menu, or a palette from the product category", "2026 H1",
     "The menu entry becomes the default: 'AI product' maps to violet, 'finance' to navy. Derive from the subject instead."),
    ("Score the page out of 10 or 100", "2026",
     "Thresholds had no source and invited gaming. Findings are grouped by consequence instead."),
    ("Always use 1px borders / always use 0.5px borders", "2026",
     "Both rules circulate. What matters is one hairline value, checked on a 1x display."),
]
