# Direction for persuade surfaces

Use this before designing a landing, pricing, launch or portfolio page. The goal is a page that could only belong to this product. There is no style menu here on purpose: a menu entry becomes the next default. The three styles in `modern.md` are for product screens; do not dress a marketing page in them.

## 1. Find the material

Work from the subject, not from adjectives. "Modern, clean, trustworthy" describes every page. Collect from the brief, the product, its docs and its users:

- **Objects**: what sits on the table when this work gets done? Waybills, test strips, call sheets, patch cables.
- **Places and light**: a night control room, a clinic at 7 a.m., a print shop.
- **Notation**: how does the trade write things down? Ledger rules, seat maps, tuning charts, diff hunks.
- **Words**: what do practitioners say that outsiders do not?
- **The moment**: the instant when the product proves itself.

If the brief does not say what the product is, who uses it and what the page must get them to do, decide the most plausible answer, say so in one line and continue.

## 2. Write the plan

Keep it to about ten lines.

| Decision | What to write |
|---|---|
| Idea | One sentence linking the material to the page |
| Ground and ink | Values, and why they suit this subject. Write down three grounds from three different things in the material (an object, a place at an hour, a print or a package), then choose. The first that comes to mind is usually the one from the last job |
| Accent | One value and one job |
| Further colours | Only if they mean something. Four to six named colours in total |
| Type | The face or faces, the role of each, where they come from, their licence |
| Layout | One sentence, plus a rough block sketch |
| Signature | The one element people will describe to someone else |
| Opening | The first thing on the page and why it is the strongest true thing available |

Then one line for every region of the page, before any code:

| Region | What the reader decides here | Form | Picture or evidence |
|---|---|---|---|
| Rooms | Which one is ours | Large, one after another | Each drawn from its own text |
| Around | Is a second night worth it | A map with walking times | The coast itself |
| Rules | Nothing, looks it up | Plain list | None, and that is right |

The opening is one peak. **Choose a second one**, the region where people make up their mind, and give it the same care. If three regions in a row have "none", one of them has more to show than you gave it.

Commit to one direction. Offer an alternative in a sentence if it is truly different; do not hand over three moods to choose from unless asked.

## 3. Test the plan before building

- **Sibling test.** Would you produce the same plan for the next company in this category? Change whatever repeats. Check it against waves 1 to 3 in `tells.md`.
- **Swap test.** Put a competitor's name on it. If it still works, the idea is about the category and not the product.
- **Silhouette test.** Blur the layout to grey boxes. If it is badge, headline, two buttons, three cards, start the structure again.
- **Reason test.** Every colour and face has a "because" that mentions the subject. "Because it feels premium" does not count.

## 4. Structure

List the questions this buyer needs answered before acting, in the order they arise. Give each one section. Stop when the questions stop; there is no right number of sections.

- Open with the most characteristic real thing: the product handling a real case, its output, a claim that a sceptic would stop at.
- Show the interface at a size where it can be read. Use one coherent scenario all the way down the page, so section four continues section one.
- Vary section form because the content differs, not to a rhythm. A comparison is a table. A procedure is numbered. An argument is prose.
- Proof is named and sourced, or left out. If there are no customers yet, show the work instead.
- One primary action, named by its result. Repeat it where a decision is likely, not after every section.

## 5. Spend boldness once

One loud element, everything else disciplined. If the type is loud, keep colour quiet; if a full-bleed image carries the page, the type can be plain. When unsure what to cut, cut the second-loudest thing.

**Compose it unevenly.** Two equal halves stand still. Give one side about two thirds, let the picture run off an edge, set the words where the picture is quiet, and leave one part really empty. Each view is either open, with one thing in it, or packed on purpose; the half-filled one between them is what looks unfinished. Whatever nobody would miss goes, and what stays is large and strong enough to be seen: a shape at five percent opacity is not a decision. Two sections that follow each other do not share a skeleton. This is for pages that attract or sell. On a screen for work the client's map decides, and evenness helps.

Restraint still has to be built well. A quiet page lives on exact spacing, considered line breaks, real content and complete hover, focus and mobile states. Take one more pass at those after you feel finished: a plain page with loose details reads as unfinished.

## 6. Redesigning something that exists

Before changing anything, list what must survive: logo, brand colour, known phrases, URLs, SEO headings, anything returning users rely on. Then separate the parts that were decided from the parts that were filled in, and replace only the second kind. Say which is which in the report.

## 7. What carried four unseen sites

An inn, a music festival, a headphone shop and an illustrator's portfolio were remade with this file by sessions that knew nothing else. What made them better than the originals was the same way of working, not a shared look:

- **The picture comes out of the name or the work.** The festival is called Echo, so rings travel outwards from the letters. The illustrator's cat, flowers and hills, already on the page as small samples, became one scene that fills the opening.
- **Each picture is drawn from the text beside it.** Six rooms that shared one drawing in six tints became six rooms: the attic has its skylight, the family room its kitchen. If two items could swap pictures unnoticed, the picture says nothing.
- **One idea is carried down the page.** Stage colours mean the same in the line-up, the timetable and the map. The headphone's chosen colour also sets the ground, the buttons and the stars. An idea that ends after the opening is decoration.
- **A picture explains where it can.** Five steps of a commission are one drawing going from blank sheet to finished art. Noise outside the ear cup and a calm line between them is noise cancelling.
- **The product gets the room.** Drawn with material and light at half the screen, not as a silhouette in a box. If the client has photographs, those come first; say in the report that drawings stand in for them.

What went wrong in the same four, and what to do now:

- **The same colours twice.** Two of the four came back with a pale grey-green ground (`#edf2f2`, `#eef2f3`), near-black teal ink and a dark teal foot. It had replaced cream and terracotta and was just as unchosen. A light ground with a breath of colour, a very dark ink of the same hue and a dark foot is one recipe, whatever the hue. Other answers: plain white where the pictures bring the colour, a full strong colour, a picture as the ground, a dark page, a different ground per region because the regions are different places. `look.py` compares the page with earlier ones.
- **The same headings.** Three of four set the old label in grey and the headline in black, side by side. Let what the label says decide. It repeats the headline: merge the two and list it. It is a translation: keep it once, where it has a use. It names the region and the headline is a claim: the name is the heading, the claim is the first line of text. It is a number or a date: put it with the thing it counts.
- **A flat middle.** "Things to do nearby" stayed a white panel of text because the opening had taken all the attention. The table of regions above is there to stop that.
- **Words on a picture, in another window.** A scene that fills the opening was drawn for 1920. In a taller or narrower window it grows and slides, and its brightest thing ends up under the title. Decide where the words live before you draw: a side or a band of the scene that stays one quiet tone, held by the same edge as the text column (`xMaxYMax slice` for a scene on the right), and nothing bright or busy inside it. When the window gets too narrow for both, put the picture under the words, as on the phone, and not behind them.
