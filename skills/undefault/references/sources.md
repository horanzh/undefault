# Sources and rulings

Everything here was read on 2026-12-25 and 26. Rules in this skill are written fresh; no code or passage was copied. Ideas are credited below. Facts such as durations and contrast ratios are common practice.

## What each source contributed

| Source | Licence | Used for |
|---|---|---|
| [anthropics/skills, frontend-design](https://github.com/anthropics/skills) (September 2026 revision) | Apache-2.0 | Plan before code, check the plan against known defaults, spend boldness once |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | Splitting marketing surfaces from product surfaces; source checks beside visual ones |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT | Redesign audit: keep, change, retire |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT | Structure as the strongest fingerprint; honest copy |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | Motion by frequency of use; easing and duration |
| [jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | MIT | Nested radius, optical alignment, tabular figures |
| [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | MIT | Focus, targets, URL state, forms |
| [funboy322/avoid-ai-design](https://github.com/funboy322/avoid-ai-design) | MIT | Measured defaults per model, and the idea that tells need dates |
| [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui) | MIT | Consequence over checklist; when to keep a tell |
| [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) | MIT | Interaction rules for Chinese-language products |
| [Alex-creator-001/ui-de-ai-flavor](https://github.com/Alex-creator-001/ui-de-ai-flavor) | MIT | Chinese slogan vocabulary |
| [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | Apache-2.0 | DESIGN.md format |
| [BIAsia/c2d2c, ds-govern](https://github.com/BIAsia/c2d2c) | MIT | Census, one source, full migration, frozen exceptions, gate |
| [oreo-design/oreo-ui](https://github.com/oreo-design/oreo-ui) | None yet, ideas only | Surface and spacing roles, squircle, state layering, settings experiments, agent states |

Read on 26 December 2026, ideas only:

| Source | Used for |
|---|---|
| Figma, [a designer's framework for prompts](https://www.figma.com/blog/designer-framework-for-better-ai-prompts/) | The five lines of the brief |
| Figma, [guidelines for Make kits](https://help.figma.com/hc/en-us/articles/43602393097239-Write-design-system-guidelines-for-Make-kits) | Describing a product's character in values: density, layers, colour shares, corners |
| Figma's official plugin, its guide for slides | Uneven composition; open or packed, nothing half-way |
| [First Round on how Figma judged Make](https://review.firstround.com/figma-ai-eval-process/) (May 2025) | Teaching with judged examples beside rules: `judged.md` |
| Anthropic, [frontend design through skills](https://claude.com/resources/articles/improving-frontend-design-through-skills) | Vague wishes and bans on defaults both lead to the next default |
| Apple Design Awards and App Store Awards 2026, store pages of eight of their apps | `now.md` |

The inner prompt of Figma Make is not public, and nothing here claims to know it.

## Evidence worth knowing

- **Defaults differ per model.** In avoid-ai-design's December 2026 test (10 briefs, two runs, two models), Opus 5.5 gave marketing pages a warm off-white ground 14 times out of 14. Opus 5.6 did so 0 times out of 14 and used a coloured ground every time. The sample is small and its author says so. It is the reason C6 is on `watch` and not `active`.
- **Named patterns beat a general plea.** An open pull request on anthropics/skills (1806) reports average banned patterns falling from 0.95 to 0.38 per page (21 pages per arm) once specific patterns were named. Most of the gain came from one pattern, pill buttons.
- **A general plea mostly swaps the default.** Anthropic's own Opus 5.5 guidance says this about "avoid a generic AI look". Its Opus 5.6 guidance adds that the model keeps work simple unless asked for more, which is why step 3 asks for one thing that carries the screen.

Pieces studied for composition are listed at the end of `composition.md`. Only structure and reasoning were taken from them. Phone apps are listed at the end of `mobile.md` (store pages) and of `app-finish.md` (about fifty apps on Mobbin); `assets/app-kit.css` and `assets/app-icons.svg` were drawn for this skill and are free to use with it.

## Rulings where sources disagree

| Question | Positions | Ruling | Why |
|---|---|---|---|
| Hairlines | 0.5px or 1px | One value per product | Consistency shows, the number does not; 0.5px can vanish on 1x screens |
| Press scale | 0.96 or 0.97 | 0.97 | Less movement on wide buttons |
| Type sizes | At most four, or a full ladder | Five to seven in product UI | Four forces misuse of weight; a full ladder invites drift |
| Skeletons | Mirror the content, or plain bars | Same outer size, simple inside | Stops the jump without a second layout to maintain |
| Eyebrow labels | Ban, or keep when informative | Delete by default; sentence case if kept | Most repeat the heading |
| Number of sections | Eight or more, six to nine, no quota | No quota | Buyer questions decide |
| Scoring | Out of 10 or 100, or none | None | A number without a source invites gaming |
| Directions offered | Three options, or one | Marketing pages: one, with an alternative in a sentence. Product screens: one of three tested styles, chosen by how the screen is used | Three moods move the decision back to the reader. Extra styles made only to differ were rejected by the designer who judged the pages |
| Black and white | Never pure, or fine | Fine once chosen as a token | Tinting everything is itself a habit |
| Squircle multiplier | 1.25 or 1.5 | 1.25 with `superellipse(1.5)` | As in oreo-ui |
| Inter | Ban, or allow | Fine in product UI, a missed choice on marketing pages | Banning it only moved models to the next few faces |

## Limits

- The scanner reads source with patterns. It misses classes built at runtime and can flag deliberate choices.
- The findings on settings pages come from oreo-ui's published experiments and were not repeated here.
- Measured once, on 2026-12-25, with Claude Opus 5.6: three cases, one run each with and without the skill, graded against criteria written beforehand by the skill's own author and not blind. 18 of 19 criteria with, 14 of 19 without. The audit case showed no difference. The runs with the skill used 37% more tokens. One run per case cannot separate the skill from chance.
- That test also showed that the first gate missed most ordinary drift (6 of 20 samples caught). It was rebuilt afterwards and catches all 20, but the three cases were not run again with the new version.
