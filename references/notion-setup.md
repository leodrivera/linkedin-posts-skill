---
name: notion-setup
schema_version: 1
description: Idempotent Notion MCP bootstrap protocol for the LinkedIn Posts workspace. Run by either sub-skill on first use per session. Resolved DB IDs are cached in the gitignored `config.local.md` at the repo root, under its `notion:` block, per-user.
---

# Notion Setup Protocol

Both `linkedin-curator` and `linkedin-post-generator` depend on two Notion databases living under a parent page titled **`LinkedIn Posts`** in the user's own workspace. This file documents the idempotent, skill-driven setup protocol. It is shared/tracked in git — it never contains real workspace IDs. Each user's resolved IDs (parent page + both data sources) are cached in `../config.local.md`'s `notion:` block, a gitignored file, so cloning this repo doesn't leak one user's private Notion workspace structure into another's. See `../config.local.md.example` for the shape.

This is **not a standalone script** — Notion MCP tools (`mcp__claude_ai_Notion__*`) are only callable inside a Claude turn. The skill executes this protocol directly via MCP.

## Tools used

- `mcp__claude_ai_Notion__notion-fetch`
- `mcp__claude_ai_Notion__notion-search`
- `mcp__claude_ai_Notion__notion-create-database`
- `mcp__claude_ai_Notion__notion-update-data-source`
- `mcp__claude_ai_Notion__notion-create-pages`
- `mcp__claude_ai_Notion__notion-update-page`

## Protocol (run once per session, on first Notion-touching call)

### Step 0 — Resolve the parent page

Read `../config.local.md`'s `notion:` block. If `parent_page_id` is present (not `<unset>`), `notion-fetch` it to confirm it still resolves and use it as `{parent_page_id}` below. Otherwise:

1. If `../config.local.md` doesn't exist yet, create it from `../config.local.md.example`.
2. `notion-search` for a page titled `LinkedIn Posts`. If found, use its ID.
3. If not found, ask the user to create a page titled `LinkedIn Posts` in their Notion workspace (or tell you where it should live), then resolve its ID.
4. Write the resolved ID into `../config.local.md`'s `notion.parent_page_id`.

### Step 1 — Check cache

Read the `notion:` block in `../config.local.md`. If both `inspirations_data_source_id` and `posts_data_source_id` are present (not `<unset>`):

1. `notion-fetch` each `collection://{id}` to confirm it still resolves.
2. If both resolve → cache in-process for the rest of the session, **done**, skip to using the DBs.
3. If either fails to resolve → treat as absent, fall through to Step 2.

### Step 2 — Discover existing DBs under the parent page

1. `notion-fetch` the parent page `{parent_page_id}`.
2. List child blocks. Collect any `<database url="collection://...">` blocks.
3. For each, `notion-fetch` and check its title against `Inspirations` and `Posts`.
4. Record which of the two already exist (with their `data_source_id`s) and which are missing.

### Step 3 — Create `Inspirations` if missing

`notion-create-database` with `parent` = the `LinkedIn Posts` page (`{parent_page_id}`), `title` = `Inspirations`, schema **without** the `Used For` relation (Posts may not exist yet):

```sql
CREATE TABLE (
  "Title" TITLE,
  "URL" URL,
  "Source" SELECT('LinkedIn':blue, 'Blog':green, 'Talk':purple, 'Other':gray),
  "Themes" MULTI_SELECT('docker':orange, 'airflow':blue, 'career':pink, 'dbt':green, 'leadership':purple, 'mlops':red),
  "Why It Works" RICH_TEXT,
  "Captured" DATE,
  "Status" SELECT('New':blue, 'Reviewed':yellow, 'Used':green, 'Archived':gray)
)
```

`Themes` options are a starting set — grow this multi-select over time as new themes appear; Notion allows new options to be added on write.

Parse `<data-source url="collection://{inspirations_data_source_id}">` from the response. Store it.

If `Inspirations` already exists (Step 2), skip creation and use its existing `data_source_id`.

### Step 4 — Create `Posts` if missing

`notion-create-database` with `parent` = the `LinkedIn Posts` page, `title` = `Posts`, schema **including** the `Sources` relation to `Inspirations` (which now exists from Step 3):

```sql
CREATE TABLE (
  "Title" TITLE,
  "Status" SELECT('Curated':blue, 'Image-Ready':yellow, 'Scheduled':purple, 'Published':green),
  "Template" SELECT('Lessons-learned':blue, 'Explainer':green, 'Career-story':pink, 'Contrarian':red, 'Project-recap':orange),
  "Hook" RICH_TEXT,
  "Anchor Experience" RICH_TEXT,
  "Final Text" RICH_TEXT,
  "Hashtags" MULTI_SELECT,
  "Image Path" RICH_TEXT,
  "Hero Style" SELECT('draftpaper':blue, 'terminal':green, 'schematic':purple, 'sketchnote':yellow),
  "Sources" RELATION('{inspirations_data_source_id}'),
  "Engagement Question" RICH_TEXT,
  "Char Count" NUMBER,
  "Published" DATE
)
```

`Created` (created-time) is added automatically by Notion to new databases — do not declare it explicitly.

Parse `<data-source url="collection://{posts_data_source_id}">` from the response. Store it.

If `Posts` already exists (Step 2), skip creation and use its existing `data_source_id`.

### Step 5 — Wire the dual relation (once)

If `Sources` was just created in Step 4 as part of a fresh `Posts` DB, Notion may already create it as a one-way relation. Check whether `Inspirations` now has a back-reference property:

1. `notion-fetch` `collection://{inspirations_data_source_id}`.
2. If a property named `Used For` (relation back to `Posts.Sources`) **already exists** → the relation is already two-way. Done.
3. If not → `notion-update-data-source` on `Posts`, updating the `Sources` property to set `dual_property` / two-way sync against `Inspirations`, with the back-reference property named `Used For`.

**Do not** separately create a `Used For` property on `Inspirations` via `notion-create-database`/`notion-update-data-source` — that produces two unlinked relations. The back-reference must come from marking `Posts.Sources` as a synced two-way relation.

If both DBs already existed at Step 2 with both DBs and the `Sources ⇄ Used For` relation already wired, skip this step entirely.

### Step 6 — Cache resolved IDs

Edit `../config.local.md`'s `notion:` block, replacing `<unset>` with the resolved `inspirations_data_source_id` and `posts_data_source_id`. This makes Step 1 a no-op on future invocations.

### Step 7 — Confirm to user

Print a one-line summary of what was created vs. what already existed, e.g.:

```
✅ Notion setup: Inspirations DB created, Posts DB created, Sources ⇄ Used For relation wired.
```

or, on a cached run:

```
✅ Notion setup: using existing Inspirations + Posts databases (cached).
```

## Error handling

- **Notion MCP unavailable**: do not block — warn the user, explain that curation/generation can proceed without Notion writes (results shown inline only), and offer to retry.
- **Parent page not found**: if the cached `parent_page_id` 404s, treat it as absent — fall back to Step 0's `notion-search` re-resolution rather than hard-stopping, since the ID now lives in per-user local config and can legitimately change (new workspace, page recreated).
- **Partial creation** (e.g., `Inspirations` created but `Posts` creation fails): do **not** cache IDs; report the partial state to the user so a retry doesn't create a duplicate `Inspirations` DB. Re-running Step 2 will discover the already-created `Inspirations` DB by title.
