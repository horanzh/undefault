# Open-source parts

Checked 2026-12-26. Use a part because the screen needs it. Seen on every page, these would become the next tell. All seven come from one circle of designers, so take them as suggestions, not as a standard; any set that fits the product is as good.

| Part | Good for | Not for | Licence |
|---|---|---|---|
| [c2d2c](https://github.com/BIAsia/c2d2c) `npx skills add BIAsia/c2d2c` | Moving designs between code and Figma without losing structure (`c2d`, `d2c`); governing a design system (`ds-govern`) | One-off pages | MIT |
| [doodle-icons](https://github.com/oreo-design/doodle-icons) `@oreo-design/doodle-icons` | Hand-drawn, playful brands: education, notes, consumer, onboarding | Dense tools, finance, medical. Do not mix with a geometric set | MIT for the free set; a larger Pro set is sold separately |
| [voxel-icon](https://github.com/BIAsia/voxel-icon) | One 3D pixel object as a signature or product mark | A grid of feature icons | Skill code MIT. The 30 free icons may be used commercially but not resold or put in another icon library; the larger packs are paid |
| [oreo-design-avatar](https://github.com/BIAsia/oreo-design-avatar) `@oreo-design/avatar` | Default avatars for accounts without a photo | Standing in for real people | MIT |
| [human-avatar](https://github.com/oreo-design/human-avatar) | Realistic faces in clearly labelled sample data | Testimonials, team pages, "customers". They are AI-made, and using them as real people is deception | CC0 |
| [gradient-shimmer](https://github.com/BIAsia/gradient-shimmer) | Text while an agent is really working | Headlines, static labels | MIT |
| [gradient-spin](https://github.com/BIAsia/gradient-spin) | One running indicator | Decoration, or several at once | MIT |

If a project needs agent components, build them from the state table in `ai-product.md` on its own primitives.

## Before you add any of them

1. Does the project already have an icon set, avatar or loader? Use that one.
2. Check the licence in the repository again; it may have changed since the date above.
3. Installing a package or skill needs the user's yes. Copying one MIT file with its notice is often enough.
4. Retint it with the project's tokens. Used at its own defaults it looks like the part's demo, not the client's product.
