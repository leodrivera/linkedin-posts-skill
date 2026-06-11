# Hero Image Style Bank

Registry of reusable 1080×1080 hero-image styles for `linkedin-post-generator` step 4. Each style is a self-contained HTML/CSS template in this directory, rendered via `scripts/render_hero.py` (requires a `.canvas` element exactly 1080×1080 CSS px).

Every template starts with a marker comment `<!-- hero-style: <name> -->` — this is preserved when copied to `outputs/<slug>.html` so the style used for any past post can be detected by grepping the file.

## Available styles

| Style | File | Vibe | Fonts | When to use |
|---|---|---|---|---|
| `blueprint` | `blueprint.html` | Editorial / paper, terracotta+sage on warm paper grid, blueprint registration marks | DM Sans + Fira Code | Default. Narrative posts — Lessons-learned, Career-story, Explainer. Warm, personal, recruiter-friendly. |
| `terminal` | `terminal.html` | Dark dashboard / shell, lime-on-black, big stat + bar chart or `$ command` list | Space Grotesk + JetBrains Mono | Infra/cost/ops-heavy posts, Contrarian hot-takes, Project-recap with a single dominant metric. Punchier, "builder" vibe. |
| `schematic` | `schematic.html` | Clean light architecture diagram, indigo+cyan on a dotted blueprint grid, connected pipeline nodes / step rails | Inter + IBM Plex Mono | Architecture / system-design posts — re-platforming a data flow, explaining how components fit together. Neutral, modern, "architect" vibe. |

## Selecting a style

1. **Check recent usage** — `ls -t outputs/*.html 2>/dev/null | head -3` and grep each for `hero-style:`. Avoid repeating the same style as the immediately-previous post unless one style is clearly the better fit (don't force variety over fit).
2. **Match to Template + content** using the table below. If a runtime source spec or the user requests a specific style/vibe for this run, that overrides the table.
3. If still tied, default to `blueprint`.

| `Posts.Template` | Preferred style | Why |
|---|---|---|
| Lessons-learned | `blueprint` | Narrative, ✅/❌ bullets read better on paper texture. |
| Explainer | `blueprint` by default; `schematic` when the explainer is about **how a system/pipeline is wired together** (components and data flow, not just an abstract list). | `blueprint`'s list card suits conceptual/process steps; `schematic`'s connected node rails make a "here's the architecture" explainer read as an actual diagram. |
| Architecture / system-design (any Template) | `schematic` | Its pipeline-node metaphor (flow rails / connected steps) is the only style built to show **how components connect** — `blueprint` is narrative and `terminal` is metric-first, neither draws a data flow. |
| Career-story | `blueprint` | Warm/personal tone; terminal's hacker aesthetic undercuts a growth narrative. |
| Contrarian | `terminal` | The `$ command` framing suits a confident, opinionated claim. |
| Project-recap | `terminal` if the post has **one dominant headline metric** (e.g. "-75%", "10x"); `schematic` if the recap is a **re-platform / re-architecture** where the win is the new component layout (old pipeline vs new pipeline); `blueprint` for a **multi-step before/after** that's about process/layers rather than wiring. | `terminal` Variant A's big stat is wasted without a single hero number; `schematic` Variant A's before/after pipeline rails show two architectures side by side; `blueprint` Variant A's layer stacks handle multi-item process before/after. |

## Adding a new style to the bank

1. Create `references/hero-styles/<name>.html`, starting with `<!-- hero-style: <name> -->`, with a `.canvas` element exactly 1080×1080 CSS px (copy the canvas sizing/registration scaffolding from an existing style if useful — but the visual design itself should be distinct from existing styles, not a re-skin).
2. Define **two middle-section variants** (A: quantified before/after; B: list/steps, no comparison) following the existing convention — show one uncommented, the other as an HTML comment with a short usage note, exactly like `blueprint.html` and `terminal.html` do.
3. Add a row to the **Available styles** table above, and extend the **Template → preferred style** table with guidance for when this new style wins.
4. Document the style's placeholder set inline in the HTML comments (as `blueprint.html`/`terminal.html` do) — `STYLES.md` itself doesn't duplicate the full placeholder list, just points here.

## Placeholder quick-reference

### `blueprint.html`
- Header: `{{TITLE}}`, `{{TAG}}`, `{{HEADLINE}}` (with optional `<span class="accent">`/`<span class="strike">`), `{{SUBTITLE}}`
- Variant A (`.compare`): `{{BEFORE_LABEL}}`/`{{BEFORE_VALUE}}`, before `.layer` rows (`{{BEFORE_ITEM}}`/`{{BEFORE_ITEM_NOTE}}`, mark removed/avoided ones `layer--waste` with `{{REMOVED_ITEM}}`/`{{REMOVED_ITEM_NOTE}}`), `{{DELTA}}`, `{{AFTER_LABEL}}`/`{{AFTER_VALUE}}`, after `.layer` rows (`{{AFTER_ITEM}}`/`{{AFTER_ITEM_NOTE}}`) — up to 5 `.layer` rows total
- Variant B (`.list-mid`): `{{POINT_1..3}}` seeded (3 `.list-item` rows); add a 4th if needed
- Footer: 3–6 `.tech` items `{{TAKEAWAY_n}}` (grid is 3 columns — use 3 or 6)

### `terminal.html`
- Header: `{{TITLE}}`, `{{TAG}}` (terminal title-bar path, e.g. `repo-name — script.sh`), `{{HERO_LABEL}}` (small mono caption, e.g. `// ETL INFRASTRUCTURE COST`), `{{HERO_NUMBER}}` (big stat, e.g. `-75%`, `10x`), `{{HERO_SUBTITLE}}`
- Variant A (`.chart` + 2 commands): `{{BEFORE_LABEL}}`/`{{BEFORE_VALUE}}`, `{{AFTER_LABEL}}`/`{{AFTER_VALUE}}`/`{{AFTER_WIDTH}}` (bar-fill width, roughly matching `AFTER_VALUE`), `{{CMD_1_CODE}}`/`{{CMD_1_COMMENT}}`, `{{CMD_2_CODE}}`/`{{CMD_2_COMMENT}}`
- Variant B (`.commands`, 4 lines, no chart): `{{CMD_1..4_CODE}}` / `{{CMD_1..4_COMMENT}}`
- Footer (always present): `{{TAG_1..5}}` hashtag pills (3–5, reuse `Posts.Hashtags`)

### `schematic.html`
- Header: `{{TAG}}` (pill caption, e.g. `ARCHITECTURE / RE-PLATFORM`), `{{HEADLINE}}` (with optional `<span class="accent">`/`<span class="strike">`), `{{SUBTITLE}}` (mono caption)
- Variant A (`.flow`): two pipeline rails. Before rail — `{{BEFORE_LABEL}}`, `{{BEFORE_NODE_1..n}}` (2–4 `.node` boxes joined by `.conn` arrows; mark an eliminated node `node--drop` and label it `{{BEFORE_NODE_x}}`), `{{BEFORE_METRIC}}`. `{{DELTA}}` pill between rails. After rail — `{{AFTER_LABEL}}`, `{{AFTER_NODE_1..n}}`, `{{AFTER_METRIC}}`. Keep both rails the same node count for balance.
- Variant B (`.steps`): `{{POINT_1..3}}` seeded (3 connected `.step` rows, auto-numbered, vertical connector line); add a 4th if needed. Inline `<code>` for tool/command names.
- Footer (always present): `{{FOOTER_LABEL}}` (e.g. `STACK IN PLAY` / `COMPONENTS`) + 3–7 `{{CHIP_n}}` stack/component chips (wraps to multiple rows)
