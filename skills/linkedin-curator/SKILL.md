---
name: linkedin-curator
description: Use when the user wants topic recommendations for upcoming LinkedIn posts targeting recruiters. Pulls from the Notion Inspirations database, trending data-engineering web content, the user's resume library, and optionally a single LinkedIn URL or pasted source spec. Outputs a ranked shortlist with angles, hooks, and rationale; creates approved topics as new rows in the Notion Posts database with Status=`Curated` and back-links them to source Inspirations.
---

# LinkedIn Curator

Recommends the next 3–5 topics worth writing about, anchored in the user's real experience and tuned for a **recruiter** audience (accessible, narrative, concrete numbers — see `recruiter-tone-guide.md`).

This skill **does not** draft post text or render images — that's `linkedin-post-generator`. This skill's output is a shortlist + new `Posts` rows at `Status=Curated`, ready for the generator.

## 0. Notion setup (every session, first call only)

Read `../../references/notion-setup.md`. If `../../config.local.md`'s `notion:` block has both `inspirations_data_source_id` and `posts_data_source_id` set (not `<unset>`), `notion-fetch` each to confirm they resolve and cache for this session.

Otherwise, run the full setup protocol in that file (creates both DBs + the `Sources ⇄ Used For` relation via MCP, with user confirmation), then write the resolved IDs back into `config.local.md`.

If Notion MCP is unavailable entirely: warn the user, proceed with curation using whichever inputs don't require Notion (web search, resume, one-off URL), and skip the final "create Posts rows" step (present the shortlist inline only).

## 1. Ask which inputs to use

Ask the user (multi-select, default to all available):

1. **Notion Inspirations DB** — existing saved inspirations.
2. **Web search** — trending data-engineering content via Firecrawl.
3. **Resume / experience library** — anchor candidate topics in real projects.
4. **One-off LinkedIn URL** — react to / riff on a specific post.
5. **Runtime source spec** — pasted text, file path, or URL with extra guidance for this run only.

At least one of (1)–(4) is required. (5) is always optional and additive.

## 2. Gather data per selected input

### 2.1 Notion Inspirations DB

`notion-search` is **semantic, not an exact property filter** — it cannot do `Status=New AND Themes contains docker` server-side. Pattern:

1. `notion-search` scoped with `data_source_url=collection://{inspirations_data_source_id}` using a query relevant to the user's stated focus (or a broad query like "data engineering" if no focus given).
2. `notion-fetch` each returned page.
3. Filter in-skill on `Status` (prefer `New`, then `Reviewed`) and `Themes` (if the user gave a focus area).
4. Collect: `Title`, `URL`, `Themes`, `Why It Works`, page ID (for back-linking via `Sources` later).

### 2.2 Web search

`firecrawl:firecrawl-search` for terms like `"data engineering linkedin trending"`, `"airflow lessons learned"`, or terms derived from the user's stated focus. Pull up to ~10 results; scrape the top 3 with `firecrawl:firecrawl-scrape` for substance (themes, hook style, what made them engaging).

New finds worth tracking long-term: write back to `Inspirations` as `Status=New` rows (`notion-create-pages`, `data_source_id={inspirations_data_source_id}`) with `Title`, `URL`, `Source=Blog` (or `LinkedIn`/`Talk` as appropriate), `Themes`, `Why It Works`, `Captured=today`.

### 2.3 Resume / experience library

Read `resumes_dir` from `../../config.local.md` at the repo root (see `../../config.local.md.example`). If it's unset, or the directory it points to doesn't exist: warn the user once that curated topics won't be grounded in their real experience, skip this input, and continue with the others.

Otherwise, read `${resumes_dir}/*.md` and extract concrete projects, metrics, tools, and outcomes that could anchor a post (`Anchor Experience`).

### 2.4 One-off LinkedIn URL

`WebFetch` the URL (Firecrawl blocks LinkedIn — established prior). Extract the core theme and what made the post work. Propose 2–3 **differentiated** angles the user could take on the same theme — not a copy.

Optionally insert as an `Inspirations` row (`Status=New`, `Source=LinkedIn`) if the user wants it tracked.

### 2.5 Runtime source spec

If the user provided pasted text / a file / a URL with extra guidance for this run, read it and weight it **heavier than the static references** for steps 3–4 below — it does not overwrite `references/*.md`, just augments this invocation.

## 3. Cluster and deduplicate

1. Cluster gathered material by theme (docker, airflow, dbt, career, leadership, mlops, etc.).
2. Deduplicate against existing `Posts` rows: `notion-search` scoped to `data_source_url=collection://{posts_data_source_id}`, fetch results, compare `Title` (fuzzy) and `Themes`/`Template` overlap. Drop or de-prioritize candidates that closely match a recently curated/published post.

## 4. Build the shortlist

For each of 3–5 candidate topics, produce:

- **Working title**
- **Hook idea** (1 line, per `linkedin-best-practices.md` hook formulas)
- **Template** — one of `Lessons-learned` · `Explainer` · `Career-story` · `Contrarian` · `Project-recap` (see `post-templates.md`)
- **Anchor Experience** — short excerpt from the resume/experience library grounding the topic in something real
- **Recruiter angle** — one sentence on why this signals competence to a hiring manager
- **Differentiation note** — what makes this take different from generic content on the topic
- **Suggested Hashtags** (3–5, per `linkedin-best-practices.md`)
- **Source Inspiration row IDs** (if any inspirations drove this candidate)

## 5. Present and get approval

Show the shortlist in chat, ranked, with rationale. Ask the user which to promote (any number, including zero or "all").

## 6. Create approved Posts rows

For each approved topic, `notion-create-pages` with `parent.data_source_id={posts_data_source_id}`:

| Property | Value |
|---|---|
| `Title` | working title |
| `Status` | `Curated` |
| `Template` | chosen template |
| `Hook` | hook idea |
| `Anchor Experience` | resume excerpt |
| `Hashtags` | suggested hashtags |
| `Sources` | relation to source Inspiration page IDs (if any) |

Leave the page body empty — the user may add editorial notes later, and the generator doesn't depend on it.

Confirm to the user: `✅ Created {n} Posts rows at Status=Curated: {titles}`.

## Tools used

- `mcp__claude_ai_Notion__notion-fetch`, `notion-search`, `notion-create-database`, `notion-create-pages`, `notion-update-page`, `notion-update-data-source`
- `firecrawl:firecrawl-search`, `firecrawl:firecrawl-scrape`
- `WebFetch` (one-off LinkedIn URLs)
- `../../references/notion-setup.md`, `../../references/recruiter-tone-guide.md`, `../../references/post-templates.md`, `../../references/linkedin-best-practices.md`

## Out of scope

- Drafting full post text or rendering hero images — invoke `linkedin-post-generator` on a `Curated` row for that.
- Multi-audience tone variants — recruiters only (v1).
