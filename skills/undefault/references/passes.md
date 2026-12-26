# Three passes

Three prompts working designers use every day, put in the order in which they help. A Remake or a Build runs all three. If the user sends one of them alone, run only that one, on the whole screen, and rework the screen rather than listing remarks.

| The user says | Pass | When, in a Remake or Build |
|---|---|---|
| 不要用小的文字或标注来解释界面，让内容和 UI 说话。"Let the UI and content speak" | 1. Speak | While choosing layout, graphics and components |
| 重新思考所有字体的信息结构和权重，建立字体大小的规格和顺序，重新做一遍 | 2. Type | After the layout is settled, before styling |
| 整体地看一遍画面，把所有元素对齐，保留合适的间距，保持视觉上的平衡，重新改一遍 | 3. Whole picture | On the rendered result, every time |

## 1. Speak: let the UI and the content speak

If a part needs a small line of text to be understood, that part is wrong. Redesign it; do not annotate it.

- **Stranger test.** Someone who has never seen the product looks for two seconds. Can they say what the big number is, what the graphic shows and what to do next? If you have to explain it, it fails, however striking it is.
- **Graphics use a form everyone reads already**: a bar, a ring, a line, columns, a calendar. No metaphors (containers, lunch boxes), no fields of unit squares, no map of tiles. If the old page had a form people read at once, keep the form and restyle it.
- **A graphic belongs to its own numbers.** Label and value sit directly on top of it or inside it, closer than anything else. A bar under "Saved ¥100,000" reads as progress of the savings, whatever it was meant to show.
- **No graphic is a good answer.** "900 / 1,000" may say it all. Draw only when the shape tells something faster than the figure.
- **Controls name their result** and look like what they do. Time stamps that jump, links and rows that open must look as if they can be clicked.
- Add no hints, legends, captions or taglines. Order, grouping and form do that work.
- **On a client's screen every fact stays.** What may go is a word that only explained the old layout, once the new one shows the same thing by itself: "click a call for details" after the rows open and carry a chevron, "Number" in front of a phone number. Put the word in the accessible name if it helps there, and list each case in the report. Help texts, conditions, warnings and the client's own claims are content and stay.

## 2. Type: one order for all text

Do it on paper before touching the styles.

1. List every kind of text on the screen: title, main figure, item name, value, body, label, help, state, button, time.
2. Order them by what the reader needs first. Merge kinds that have the same rank.
3. Give each rank one size, line height, weight and ink. Four or five sizes for a screen, two or three weights, two inks and one for trouble. Neighbouring ranks must differ clearly: about 1.25 times in size, or a step in weight or ink.
4. Write the table into the tokens and use nothing else.

| Rank | Phone app | Desktop product | Used for |
|---|---|---|---|
| Lead | 40 to 64 / 500 to 600, only if there is a figure for it | 32 to 64 / 600 | The one figure of the screen |
| Heading | title 20 to 24 / 600, section 16 to 17 / 600 | 20 to 24 / 600 | Titles, amounts to decide on |
| Item | 15 to 16 / 500, button 600 | 15 to 17 / 600 | Names, values, buttons |
| Text | 15 / 400, reading 17 | 15 / 400 | Body, options |
| Support | 13 / 400, muted | 13 / 400, muted | Labels, dates, changes |

- The same kind of text looks the same everywhere. A label is never larger than its value, a greeting never larger than the result.
- Nothing under 12px except initials in an avatar and tab bar labels (11).
- Bold is for what the eye should find. If a third of the words are bold, none are; on a phone the limit is about 15%. Grey the neighbour first.
- Check: cover the colour and the boxes. The order must survive with type alone.

## 3. Whole picture: align, space, balance

Render the screen at 1920 × 1080, 1280 × 800 and on a phone (390 × 844). Look at the picture, not at the code. Desktop pages are often reviewed full screen; a layout that was only checked at 1280 can fall apart there.

- **Shrink first.** Look at the page at a third of its size, beside the old one: `compare.py old.html new.html --shot both.png` makes that picture. Name what you see first, second and third, and count the blocks. It should be the same first, second and third as in the old page. If a chart shrank, if nothing comes first, or if the old page looks calmer, go back to steps 4 to 7 of `modern.md`. Moving pixels will not save it.
- **Group.** Blocks are told apart by space and surface, not by lines. The gap inside an item is smaller than the gap to the next item. When the parts of one item stand further apart than two different items, the page looks scattered however well it is aligned.
- **Align.** Follow the left edges from top to bottom: title, sections, rows and cards should share one or two lines per column. Figures end on one right edge. Text in one row shares a baseline. Buttons in one row share a height. Anything a few pixels off a line moves onto it.
- **Space.** Three distances are enough, each at least 1.5 times the one before: inside a group, between groups, between sections (8, 16, 32 for example). The same relation gets the same distance everywhere.
- **Balance.** On a client's page, **area follows the old page: what had the most room keeps it at every width**, also when that is a chart. On a new page, area follows use. A graphic you added yourself never takes the room of the work. No crowded column beside an empty field. One dark or strongly coloured spot, not three.
- **Count.** On a new phone screen, the first view holds at most four groups, one graphic and one solid button. If a card holds two sets of figures and a graphic and three bars, it is two cards or it has too much emphasis: keep the content, take away boxes, colour and size.

Do not nudge single values. Go back to grid and tokens, rebuild the part, render again. Two rounds are normal.
