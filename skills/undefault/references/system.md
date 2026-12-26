# Lock: a design system the coding agent follows

A component library does not stop drift. An agent under pressure writes `rounded-[13px]` and moves on. What works is **convergence plus freezing**: reduce the values to a small set in one place, then make adding to that set a visible act. The method follows the `ds-govern` skill (BIAsia/c2d2c, MIT), with a portable gate that needs only Python.

## Procedure

**1. Census.** Run `undefault.py census <src>` and look at three representative screens. List what is really used: sizes, radii, colours, duplicate components (four buttons, two dialogs).

**2. Propose.** For each group say what survives, what merges into it and what is dropped. Show counts and the screens that will visibly change. Fill in `assets/DESIGN.template.md`.

**Stop here and get the owner's yes.** Merging twenty-four font sizes into seven changes how the product looks, and that is their decision. If nobody can answer, deliver the proposal and leave the code unmigrated. Broken details, such as a tag stretched to the height of the button beside it, are not part of that question: repair them now, or the owner compares a proposal with a bug.

**3. One source.** Put every surviving value in one token file (CSS custom properties, or `@theme` in Tailwind v4). One component per job. Then copy `scripts/undefault.py` and `scripts/tells.py` into the project's own `scripts/` folder, so that the check works for people and CI without this skill, and write down what the system decided in `.undefault.json`:

```json
{
  "system": {
    "classes": ["text-sm", "rounded-md"],
    "spacing": ["0", "1", "2", "3", "4", "6"],
    "retired": {"button-primary": "btn", "panel": "card"},
    "elements": {"button": "Button in src/ui.tsx"}
  }
}
```

`classes` are stock Tailwind utilities that are steps in this system; steps defined in a v4 `@theme` block count already. `retired` and `elements` name the replacement that the gate will print. The gate checks spacing steps, retired classes and bare elements only when they are declared, so an empty file leaves those holes open. Add `"tokens": ["src/tokens.css"]` only for a file that holds nothing but tokens: listed files are not checked at all.

**4. Migrate in one pass** per area, with before and after renders. Half-migrated systems teach the agent both patterns. Commit area by area so that a bad one can be reverted.

**5. Freeze.** `undefault.py freeze <src>` writes `.undefault-baseline.json`: the exceptions that remain, counted per file and value. The baseline may shrink and may not grow. It refuses to re-freeze with new values unless someone passes `--grow`, which should be the owner's decision and visible in the diff.

**6. Gate.** `undefault.py gate <src>` exits 1 on a new raw colour, stock colour, type, radius or shadow class, arbitrary value, literal size, radius, spacing or shadow, inline style value or curve, and on anything `.undefault.json` rules out. It names the replacement. The message matters: an agent that reads "use a radius token" fixes it, one that reads "lint error" adds an ignore.

```yaml
# .github/workflows/design.yml: propose this, add it only if the owner agrees
- run: python3 scripts/undefault.py gate src
```

**7. Delete** the merged components and unused tokens. An agent copies what it finds, and dead code is found too.

**8. Tell the agent.** In `CLAUDE.md` / `AGENTS.md`, keep it to a pointer:

```markdown
UI work: read DESIGN.md first. Use tokens from src/styles/tokens.css and components from src/ui.
After UI changes run `python3 scripts/undefault.py gate src`. Fix what it reports; do not edit the baseline.
```

Long rule lists in that file are skimmed. One line, one source, one check.

**9. Prove it.** First test the gate: add a scratch file with one drift of each kind (a stock size, a stock shadow, an off-scale gap, a retired class, a bare button, an inline style), confirm that each fails, then delete the file. A gate that passes everything looks the same as a system that works. Then ask the agent for a screen the system has never seen. If it needs a value that does not exist, decide with the owner whether the system lacks a step or the screen should bend.

## Writing rules an agent can follow

A rule needs enough to be applied and argued with:

```markdown
### Status badges
When: a row differs from its normal state.
Do: <Badge tone="warning">Payment failed</Badge>
Not: a badge on every row, or a coloured dot alone.
Instead: leave the normal state unmarked.
Because: if every row is marked, nobody sees the failing one.
Check: open the list with one failed item. Can you find it in a second?
```

For each component cover four parts: the pieces it is made of, its states, its wording, and where it sits in a layout. Most drift comes from the last two, which component docs tend to skip.

- Record the reason. It lets an agent handle a case the rule did not foresee.
- Give the value and the token name, never an adjective.
- Say what to do instead of each "don't".
- Keep rules that someone broke at least once. Delete the ones nobody would break.

## What to hand over

`DESIGN.md`, the token file, a preview route or page that shows every component in every state in both themes, the agent pointer, `.undefault.json`, the baseline and the two script files. For a client team, add half a page: how to propose a new token, who approves it, and when to review the system again.

`DESIGN.md` follows Google's open format (YAML tokens plus prose), so other tools can read it. If the project already uses Node, `npx @google/design.md lint DESIGN.md` checks the file itself; ask before adding it.

## Keeping this skill current

Defaults move with the models. Review `scripts/tells.py` when a major model ships, or each quarter: generate a few pages from neutral briefs without the skill, look for what repeats, then add, move to `watch` or retire entries with a date. Run `undefault.py docs` and the tests.

Taste moves with the calendar. `now.md` holds everything that dates: systems, what good new products do, what is getting old. It is trusted for 90 days; `look.py` says when they are over, and the file ends with how to refresh it. Keep years and system versions out of every other file, so that one file is all there is to update. `judged.md` grows with each opinion a user gives.
