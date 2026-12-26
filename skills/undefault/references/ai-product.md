# Product UI and AI agent interfaces

People come to an operate surface to finish something. Familiar controls build trust here, so originality belongs in how well the work is modelled, not in odd buttons.

## Ground rules

- One sans family at fixed `rem` sizes is enough. No fluid display type inside an app.
- Accent marks the primary action, the current selection or a state. It does not decorate.
- No choreographed page entrance. Most transitions take 150 to 250ms.
- Density is a feature for people who use the screen daily. Remove noise rather than information.
- Name the question the screen answers. The answer gets the most room; the rest becomes a line, a table or another page.
- Put filters, selected tab, page and open record in the URL so that reload, back and sharing work.

## The state list

Draw these before polishing the default. Mark any that cannot happen.

| State | What the screen has to say |
|---|---|
| First use | What will appear here and the one action that makes it appear |
| No results | What was searched, and a way to widen it |
| Loading | Keep the final outer size so nothing jumps. Simple bars inside; do not mimic every detail |
| Partial | What arrived, what is missing, whether it is still coming |
| Error | What failed, what was kept, what to do next, next to the thing that failed |
| No permission | Who can grant it, and how to ask |
| Offline or stale | How old the data is |
| Too much | 200-character names, 10,000 rows, 40 tags |
| Success | The changed object itself; a toast only if the change is out of view. Keep the verb: "Publish" leads to "Published" |

A busy button keeps its label and its width. Dangerous actions name the object and what is lost, and offer undo if it is possible.

## Agent and generation states

A generated screen often stops at a prompt box and a spinner. An AI product lives in what happens between request and result.

| State | Design it so that |
|---|---|
| Thinking | A quiet line says what it is working on. Shimmer only while it is true. Reasoning folds away and stays available |
| Streaming | Text appears in place, the page does not jump, and scrolling up stops auto-follow |
| Tool call | Name, target and status fit in one row and expand to input and output. A run of similar calls collapses into a count |
| Waiting for approval | What will happen, to which object, and what cannot be undone. Reject is as easy to reach as approve. Never approve by timeout |
| Long run | Steps done, current step, elapsed time. It survives a reload and notifies when it ends |
| Stopped | Keep partial output, label it as stopped, offer continue |
| Failed | The step that failed, the cause in plain words, retry from there |
| Result | The artefact itself (diff, table, draft) with accept, edit and discard. Show what changed, not only the new version |
| Sources | Next to the claim they support, openable, visibly different when missing |
| Uncertain | Say what was not found or checked. Do not show an invented confidence percentage |
| Limits | Usage and context where they affect the next step, before the limit is hit |
| Undo | Available for whatever the agent changed, with a log of who changed what |

Principles behind the table:

- **Show the object, not the conversation.** A contract tool opens on the contract. Chat is one way to act on it.
- **Name AI features by the job**: "Summarise thread", not "AI Magic". No sparkle needed.
- **Put the reason next to the button.** Someone asked to approve must see what and why without opening another view. A clean row with a lone "Approve" is worse than a busy one with the evidence in it.
- **One owner per fact.** If the timestamp, model or status shows in the header, do not repeat it on the row.
- **Copy shows that it copied**, in place, for a second or two.
- **One change, everywhere.** After a decision, every place that shows the old state updates: row, total, count and draft.
- **Separate what the person wrote from what was generated**, in a way that survives greyscale.

## Settings and forms

These come from published settings-page experiments and component audits (`sources.md`).

- Group labels are small and stand alone. A section title does not need a description; keep help text only where someone would choose wrongly without it.
- Row: label and value at the left, one control at the right. In a narrow container the control drops under the text and aligns with the text column, not with the icon.
- Icons and avatars align to the first line of the title rather than to the centre of a multi-line block.
- Do not render empty slots for missing details.
- Page margins go from 32 to 16 when space is short.
- Long menus stay inside the viewport and may wrap long items.
- After a confirmation closes, focus returns to the control that opened it, or to the next sensible one if that is gone.
- Popovers and dialogs rendered in a portal must take the theme of the page that opened them.

## Tables and lists

- The whole row is the target. Stretch the link on the item's name so that middle click and keyboard work.
- Align figures right with `font-variant-numeric: tabular-nums`. Text aligns left.
- Badge the exception. If every row says "Active", none of them says anything.
- Truncate in the middle for IDs and paths, at the end for names, with the full value reachable.
- Bulk actions appear when something is selected and say how many.

## Dashboards

If the brief is "a dashboard", find the decision it supports. Lead with the one figure that drives that decision, its target or comparison, and the reason it moved. Two or three supporting views are plenty. A chart needs a question; a sparkline without a scale is decoration.
