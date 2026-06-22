# Hero Image Style Bank

Registry of reusable 1080×1080 hero-image styles for `linkedin-post-generator` step 4. Each style is a self-contained HTML/CSS template in this directory, rendered via `scripts/render_hero.py` (requires a `.canvas` element exactly 1080×1080 CSS px).

Every template starts with a marker comment `<!-- hero-style: <name> -->` — this is preserved when copied to `outputs/<slug>.html` so the style used for any past post can be detected by grepping the file.

## Available styles

| Style | File | Vibe | Fonts | When to use |
|---|---|---|---|---|
| `draftpaper` | `draftpaper.html` | Editorial / paper, terracotta+sage on warm paper grid, drafting-table registration marks | DM Sans + Fira Code | Default. Narrative posts — Lessons-learned, Career-story, Explainer. Warm, personal, recruiter-friendly. |
| `terminal` | `terminal.html` | Dark dashboard / shell, lime-on-black, big stat + bar chart or `$ command` list | Space Grotesk + JetBrains Mono | Infra/cost/ops-heavy posts, Contrarian hot-takes, Project-recap with a single dominant metric. Punchier, "builder" vibe. |
| `schematic` | `schematic.html` | Clean light architecture diagram, indigo+cyan on a dotted blueprint grid, connected pipeline nodes / step rails | Inter + IBM Plex Mono | Architecture / system-design posts — re-platforming a data flow, explaining how components fit together. Neutral, modern, "architect" vibe. |
| `sketchnote` | `sketchnote.html` | Handwritten notebook / whiteboard, plain white ruled paper with navy ink + magenta/teal highlighter, sticky-note before/after, circled margin numbers, washi-tape accents | Architects Daughter + Caveat + Patrick Hand | Lessons-learned and Career-story posts that want a warmer, more personal/informal feel than `draftpaper`'s editorial paper — looks hand-annotated rather than designed. Also good for "field notes" / quick-tip posts. |

## Selecting a style

1. **Check recent usage** — `ls -t outputs/*.html 2>/dev/null | head -3` and grep each for `hero-style:`. Avoid repeating the same style as the immediately-previous post unless one style is clearly the better fit (don't force variety over fit).
2. **Match to Template + content** using the table below. If a runtime source spec or the user requests a specific style/vibe for this run, that overrides the table.
3. If still tied, default to `draftpaper`.

| `Posts.Template` | Preferred style | Why |
|---|---|---|
| Lessons-learned | `draftpaper` by default; `sketchnote` when the post should feel informal/personal — a quick field note or hot-take rather than a polished editorial piece. | `draftpaper`'s ✅/❌ bullets read crisp on paper texture for a considered narrative; `sketchnote`'s sticky-note/handwriting metaphor reads as a raw, in-the-moment note. |
| Explainer | `draftpaper` by default; `schematic` when the explainer is about **how a system/pipeline is wired together** (components and data flow, not just an abstract list). | `draftpaper`'s list card suits conceptual/process steps; `schematic`'s connected node rails make a "here's the architecture" explainer read as an actual diagram. |
| Architecture / system-design (any Template) | `schematic` | Its pipeline-node metaphor (flow rails / connected steps) is the only style built to show **how components connect** — `draftpaper` is narrative and `terminal` is metric-first, neither draws a data flow. |
| Career-story | `draftpaper` by default; `sketchnote` for an even warmer, more vulnerable/personal tone (e.g. a story told like a journal entry). | Warm/personal tone; terminal's hacker aesthetic undercuts a growth narrative. `sketchnote`'s handwriting pushes warmth furthest — use when the post reads more like a reflection than a polished case study. |
| Contrarian | `terminal` | The `$ command` framing suits a confident, opinionated claim. |
| Project-recap | `terminal` if the post has **one dominant headline metric** (e.g. "-75%", "10x"); `schematic` if the recap is a **re-platform / re-architecture** where the win is the new component layout (old pipeline vs new pipeline); `draftpaper` for a **multi-step before/after** that's about process/layers rather than wiring. | `terminal` Variant A's big stat is wasted without a single hero number; `schematic` Variant A's before/after pipeline rails show two architectures side by side; `draftpaper` Variant A's layer stacks handle multi-item process before/after. |

## Adding a new style to the bank

1. Create `references/hero-styles/<name>.html`, starting with `<!-- hero-style: <name> -->`, with a `.canvas` element exactly 1080×1080 CSS px (copy the canvas sizing/registration scaffolding from an existing style if useful — but the visual design itself should be distinct from existing styles, not a re-skin).
2. Define **up to three middle-section variants** following the existing convention — show one uncommented, the others as HTML comments each with a short usage note:
   - **Variant A** — quantified before/after comparison.
   - **Variant B** — list/steps, no comparison.
   - **Variant C** (optional) — single callout: one standalone quote, insight, or one-liner claim, no list and no comparison. Use for posts anchored on one quotable statement (a contrarian claim, a lesson stated plainly) rather than a sequence or a before/after. Skip Variant C for a style if a single-callout layout doesn't fit its visual metaphor — it's optional, not required.
3. Add a row to the **Available styles** table above, and extend the **Template → preferred style** table with guidance for when this new style wins.
4. Document the style's placeholder set inline in the HTML comments (as `draftpaper.html`/`terminal.html`/`schematic.html` do) — `STYLES.md` itself doesn't duplicate the full placeholder list, just points here.

## Placeholder quick-reference

### `draftpaper.html`
- Header: `{{TITLE}}`, `{{TAG}}`, `{{HEADLINE}}` (with optional `<span class="accent">`/`<span class="strike">`), `{{SUBTITLE}}`
- Variant A (`.compare`): `{{BEFORE_LABEL}}`/`{{BEFORE_VALUE}}`, before `.layer` rows (`{{BEFORE_ITEM}}`/`{{BEFORE_ITEM_NOTE}}`, mark removed/avoided ones `layer--waste` with `{{REMOVED_ITEM}}`/`{{REMOVED_ITEM_NOTE}}`), `{{DELTA}}`, `{{AFTER_LABEL}}`/`{{AFTER_VALUE}}`, after `.layer` rows (`{{AFTER_ITEM}}`/`{{AFTER_ITEM_NOTE}}`) — up to 5 `.layer` rows total
- Variant B (`.list-mid`): `{{POINT_1..3}}` seeded (3 `.list-item` rows); add a 4th if needed
- Variant C (`.callout`): `{{CALLOUT_QUOTE}}` (the standalone statement, large serif/quote styling), `{{CALLOUT_ATTRIBUTION}}` (optional small line beneath, e.g. "— the lesson")
- Footer: 3–6 `.tech` items `{{TAKEAWAY_n}}` (grid is 3 columns — use 3 or 6)

### `terminal.html`
- Header: `{{TITLE}}`, `{{TAG}}` (terminal title-bar path, e.g. `repo-name — script.sh`), `{{HERO_LABEL}}` (small mono caption, e.g. `// ETL INFRASTRUCTURE COST`), `{{HERO_NUMBER}}` (big stat, e.g. `-75%`, `10x`), `{{HERO_SUBTITLE}}`
- Variant A (`.chart` + 2 commands): `{{BEFORE_LABEL}}`/`{{BEFORE_VALUE}}`, `{{AFTER_LABEL}}`/`{{AFTER_VALUE}}`/`{{AFTER_WIDTH}}` (bar-fill width, roughly matching `AFTER_VALUE`), `{{CMD_1_CODE}}`/`{{CMD_1_COMMENT}}`, `{{CMD_2_CODE}}`/`{{CMD_2_COMMENT}}`
- Variant B (`.commands`, 4 lines, no chart): `{{CMD_1..4_CODE}}` / `{{CMD_1..4_COMMENT}}`
- Variant C (`.callout`, single `# comment` line styled large): `{{CALLOUT_LINE}}` (the one-liner claim, rendered as an oversized `# comment`-style statement)
- Footer (always present): `{{TAG_1..5}}` hashtag pills (3–5, reuse `Posts.Hashtags`)

### `schematic.html`
- Header: `{{TAG}}` (pill caption, e.g. `ARCHITECTURE / RE-PLATFORM`), `{{HEADLINE}}` (with optional `<span class="accent">`/`<span class="strike">`), `{{SUBTITLE}}` (mono caption)
- Variant A (`.flow`): two pipeline rails. Before rail — `{{BEFORE_LABEL}}`, `{{BEFORE_NODE_1..n}}` (2–4 `.node` boxes joined by `.conn` arrows; mark an eliminated node `node--drop` and label it `{{BEFORE_NODE_x}}`), `{{BEFORE_METRIC}}`. `{{DELTA}}` pill between rails. After rail — `{{AFTER_LABEL}}`, `{{AFTER_NODE_1..n}}`, `{{AFTER_METRIC}}`. Keep both rails the same node count for balance.
- Variant B (`.steps`): `{{POINT_1..3}}` seeded (3 connected `.step` rows, auto-numbered, vertical connector line); add a 4th if needed. Inline `<code>` for tool/command names.
- Variant C (`.callout-node`): `{{CALLOUT_LABEL}}` (small mono caption above the node, e.g. `KEY DECISION`), `{{CALLOUT_TEXT}}` rendered inside a single large `.node`-styled box, centered
- Footer (always present): `{{FOOTER_LABEL}}` (e.g. `STACK IN PLAY` / `COMPONENTS`) + 3–7 `{{CHIP_n}}` stack/component chips (wraps to multiple rows)

### `sketchnote.html`
- Header: `{{TAG}}` (hand-lettered caption with pencil-icon prefix, e.g. `FIELD NOTE`), `{{HEADLINE}}` (with optional `<span class="accent">`/`<span class="strike">`), `{{SUBTITLE}}` (script-font caption line)
- Variant A (`.compare`): `{{BEFORE_LABEL}}`/`{{BEFORE_VALUE}}`, `{{BEFORE_ITEM}}` (one `.note` sticky), `{{REMOVED_ITEM}}` (one `.note.note--waste` sticky, struck through), `{{DELTA}}` (scribble-arrow callout), `{{AFTER_LABEL}}`/`{{AFTER_VALUE}}`, `{{AFTER_ITEM}}` (one `.note` sticky) — add more `.note` rows per column if needed, up to ~4
- Variant B (`.list-mid`): `{{POINT_1..3}}` seeded (3 `.list-item` rows with circled hand-drawn numbers); add a 4th if needed. Inline `<code>` for tool/command names (rendered as a highlighter-marker span)
- Variant C (`.callout`): `{{CALLOUT_QUOTE}}` (the standalone statement, large marker-font lettering with a sidebar stripe), `{{CALLOUT_ATTRIBUTION}}` (optional script-font line beneath, e.g. "— the lesson")
- Footer: `{{FOOTER_LABEL}}` (e.g. `TAKEAWAYS`) + 3–6 `{{TAKEAWAY_n}}` hand-drawn pill chips (wraps to multiple rows)
