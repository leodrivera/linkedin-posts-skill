---
name: linkedin-post-generator
description: Use when the user wants a ready-to-publish LinkedIn post (EN text + 1080x1080 PNG image) on a chosen topic. Sources content from a row in the Notion Posts database (Status `Curated`) or from a one-off LinkedIn URL. Optionally accepts a pasted source spec to tune tone for this run. Writes Final Text, Image Path, Hashtags, Char Count, Engagement Question back to the Posts row; renders the hero image to outputs/<slug>.png; updates Status to `Image-Ready`.
---

# LinkedIn Post Generator

Takes one topic and produces, in one shot: publish-ready EN post text + a 1080×1080 PNG hero image. Topic discovery is `linkedin-curator`'s job — this skill drafts and renders.

Repo root: `~/repositories/linkedin-posts-skill/` (all relative paths below are relative to this `skills/linkedin-post-generator/` directory unless otherwise noted).

## 0. Notion setup (every session, first call only)

Read `../../references/notion-setup.md`. If the **Resolved IDs** block has both `inspirations_data_source_id` and `posts_data_source_id` set, `notion-fetch` each to confirm and cache for this session. Otherwise run the setup protocol in that file (with user confirmation), then write resolved IDs back.

If Notion MCP is unavailable: still produce the text + image (steps 2–5 below), then skip step 6 and tell the user the Notion row was not updated.

## 1. Resolve the source

Ask the user for either:

- **A Posts row** (by title or page ID), or
- **A LinkedIn URL** (one-off — not yet in Notion)

### 1a. Posts row

`notion-search` scoped to `data_source_url=collection://{posts_data_source_id}` with the given title; `notion-fetch` the matched page. Read `Title`, `Template`, `Hook`, `Anchor Experience`, `Sources`.

If `Sources` has linked Inspiration pages, `notion-fetch` each for additional context (`Why It Works`, original `URL`).

If the row's `Status` is not `Curated`, tell the user and ask for confirmation before proceeding (it may already have a draft).

### 1b. LinkedIn URL

`WebFetch` the URL and summarize: theme, format, what made it engage. This is *inspiration*, not a source to copy — the generated post must be original, in the user's voice and experience.

Ask whether to create a new `Posts` row first (`notion-create-pages`, `Status=Curated`, `Title`=derived working title, `Template`=best-fit guess). If the user declines, proceed without a Notion row (skip step 6, present results inline only).

### 1c. Optional overrides

Ask if the user wants to override any defaults for this run: tone preset (default: accessible/narrative for recruiters), length target (default ~1000 chars), hashtag count (default 3–5), or a runtime source spec (pasted text/file/URL). A runtime source spec **augments** the static references below, weighted heavier for this run — it does not overwrite `references/*.md`.

## 2. Draft the post text

Read `../../references/linkedin-best-practices.md`, `../../references/post-templates.md`, and `../../references/recruiter-tone-guide.md`.

Using the row's `Template`, follow that template's structure outline from `post-templates.md`:

1. **Hook** (1–2 lines, must work standalone before the "see more" fold) — start from `Hook` if the row has one, refine per the chosen template's hook style.
2. **Body** using the template's pattern (✅/❌ bullets, → arrow chain, or numbered steps per `linkedin-best-practices.md`).
3. **Recruiter-angle line** — concrete numbers, named tools, business impact, grounded in `Anchor Experience`.
4. **Engagement question** — one line, answerable by engineers and non-engineers.
5. **Hashtags** — 3–5, mixed broad + niche, reusing existing `Posts.Hashtags` values where they fit (check a couple of recent `Posts` rows for consistency).

Apply every filter in `recruiter-tone-guide.md`: cut jargon explanations, lead with story/stakes, ≤3-line paragraphs, no AI-slop openers.

If a runtime source spec was provided, weight its guidance above the defaults in this step.

## 3. Self-review pass

Check the draft against:

- **Char count** 900–1100 (count the full text including hashtags and engagement question). If outside range, trim or expand — don't pad with filler.
- **AI-slop blacklist** (`recruiter-tone-guide.md`) — zero matches.
- **Paragraph length** — none over 3 lines.
- **Defensibility** — every number/claim must be something the user could explain in an interview. If a number looks fabricated, either ground it in `Anchor Experience` or generalize the claim (e.g., "significant" instead of an invented "47%").

Revise and re-check until all pass.

## 4. Generate the hero image HTML

1. Derive a slug from `Title`: lowercase, kebab-case, strip punctuation (e.g., `"Stop Using latest in Production"` → `stop-using-latest-in-production`).
2. Read `../../references/hero-styles/STYLES.md` and pick a style per its **Selecting a style** section (checks recent `outputs/*.html` for the last-used style, then matches `Posts.Template` + content shape; a runtime style request for this run overrides the table).
3. Read the chosen style's template, e.g. `../../references/hero-styles/draftpaper.html` or `../../references/hero-styles/terminal.html`.
4. Choose **one** middle-section variant per that template's inline comments (Variant A = quantified before/after, Variant B = list/steps, Variant C = single callout/quote — not every style has a Variant C). Remove the unused variants' markup (and their commented alternatives) from your output.
5. Fill placeholders per `STYLES.md`'s **Placeholder quick-reference** for the chosen style.
6. Write the result to `../../outputs/<slug>.html`, keeping the leading `<!-- hero-style: ... -->` marker comment.

Keep all CSS as-is (fonts, palette, `.canvas` 1080×1080, registration/chrome elements) — **no re-layout**, only content. To add a brand-new style to the bank instead of using an existing one, follow `STYLES.md`'s **Adding a new style** section.

## 5. Render to PNG

```bash
cd ~/repositories/linkedin-posts-skill && uv run python scripts/render_hero.py outputs/<slug>.html outputs/<slug>.png
```

Expect success output `Wrote outputs/<slug>.png (2160x2160)`. If it fails:

- **Missing input**: re-check step 4 wrote the file to the right path.
- **Missing `.canvas` element**: a placeholder/edit broke the markup — re-check the variant edit didn't remove or rename `.canvas`.
- **Dimension mismatch**: something changed `.canvas` width/height or padding — restore from the chosen style's CSS, only edit content inside.

On first-ever run in this repo, ensure deps are installed: `uv sync && uv run playwright install chromium` (idempotent — `install.sh` already does this, but re-run if the renderer reports a missing browser).

## 6. Update the Posts row

If a Posts row exists (from step 1a, or created in step 1b), `notion-update-page` `update_properties`:

| Property | Value |
|---|---|
| `Final Text` | the full post text from step 3 |
| `Hashtags` | hashtags used |
| `Engagement Question` | the engagement question line |
| `Image Path` | `~/repositories/linkedin-posts-skill/outputs/<slug>.png` (Rich text — local path, not a URL) |
| `Hero Style` | the style name picked in step 4 (`draftpaper`, `terminal`, `schematic`, or `sketchnote`) |
| `Char Count` | final character count |
| `Status` | `Image-Ready` |

If this update fails (Notion error): the HTML/PNG are already written locally — tell the user the row ID and the error, and that the generated files are safe in `outputs/`. Do not silently drop the output.

## 7. Report to the user

- Show the final post text inline (so it can be copy-pasted).
- Give the PNG path (`outputs/<slug>.png`) for manual upload to LinkedIn.
- Note the Notion row's new `Status=Image-Ready` (or that no row was updated, if step 1b was declined / Notion unavailable).
- Remind the user: when pasting `Final Text` from Notion into the LinkedIn post box, use **paste without formatting** (Ctrl+Shift+V / Cmd+Shift+V) — a regular paste can collapse the paragraph breaks into one block.

## 8. Ask about marking as published

If a Posts row was updated in step 6, ask the user (`AskUserQuestion`): did they already publish this post, and if so should `Status` be set to `Published` with `Published` = today's date?

If yes, `notion-update-page` `update_properties` on the row: `Status=Published`, `date:Published:start=<today, YYYY-MM-DD>`.

Then, if the row's `Sources` relation links to any `Inspirations` pages, `notion-update-page` `update_properties` on each linked Inspirations row: `Status=Used`.

If no / not yet published, leave the row at `Status=Image-Ready`.

## Tools used

- `mcp__claude_ai_Notion__notion-fetch`, `notion-search`, `notion-create-pages`, `notion-update-page`, `notion-update-data-source`
- `AskUserQuestion`
- `WebFetch` (one-off LinkedIn URLs)
- `../../references/hero-styles/STYLES.md` (style bank registry + selection), `../../references/hero-styles/*.html` (style templates), `../../references/post-templates.md`, `../../references/recruiter-tone-guide.md`, `../../references/linkedin-best-practices.md`, `../../references/notion-setup.md`
- `../../scripts/render_hero.py` (Playwright, via `uv run`)

## Out of scope

- Topic discovery — that's `linkedin-curator`.
- AI-generated images — hero images are HTML-rendered only, no Midjourney/surf-cli.
- Auto-publishing or scheduling — the user publishes manually from the LinkedIn UI.
