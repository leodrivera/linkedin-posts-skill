# LinkedIn Posts Skill

Two Claude Code skills for a personal LinkedIn workflow aimed at **recruiters**: a curator that recommends what to write next, and a generator that produces a publish-ready post — text + a 1080×1080 hero image (rendered at 2x to a 2160×2160 PNG) — in one shot. Everything is orchestrated through two Notion databases.

## What it does

- **`linkedin-curator`** — pulls from a Notion `Inspirations` database, trending data-engineering content (web search), your resume/experience library, and optionally a single LinkedIn URL or a one-off source spec. Produces a ranked shortlist of 3–5 topics with hooks, templates, and recruiter-angle rationale. Approved topics become new rows in a Notion `Posts` database at `Status=Curated`.
- **`linkedin-post-generator`** — takes one `Curated` Posts row (or a one-off LinkedIn URL), drafts the EN post text per `references/post-templates.md` and `references/recruiter-tone-guide.md`, renders a matching hero image from the `references/hero-styles/` style bank via Playwright, and writes everything back to the Posts row (including the `Hero Style` used) at `Status=Image-Ready`. After generation it asks whether the post was already published — if so, it sets `Status=Published` and marks any linked `Inspirations` rows `Status=Used`.

Target audience: recruiters / hiring managers. Tone: accessible, narrative, anchored in real project experience — see `references/recruiter-tone-guide.md`.

## Repository layout

```
linkedin-posts-skill/
├── references/                  # shared voice/format/template/setup docs
│   └── hero-styles/              # bank of reusable hero-image HTML styles + STYLES.md registry
├── scripts/render_hero.py       # Playwright: HTML -> 1080x1080 PNG
├── skills/
│   ├── linkedin-curator/SKILL.md
│   └── linkedin-post-generator/SKILL.md
├── outputs/                      # generated <slug>.html / <slug>.png (gitignored)
└── install.sh
```

## Install

```bash
./install.sh
```

This:

1. `uv sync` — installs Python deps (Playwright).
2. `uv run playwright install chromium` — installs the headless browser used for image rendering.
3. Symlinks both skills into `~/.claude/skills/`, making them invokable from any Claude Code session as `Skill: linkedin-curator` and `Skill: linkedin-post-generator`.

No separate Notion setup step — the first skill invocation creates the `Inspirations` and `Posts` databases under the `LinkedIn Posts` Notion page via MCP, with your confirmation. See `references/notion-setup.md` for the protocol and the cached database IDs.

## Usage

**Find what to write next:**

```
Skill: linkedin-curator
```

You'll be asked which inputs to draw from (Notion inspirations, web search, resume library, a LinkedIn URL, or a one-off source spec). Review the shortlist, approve the topics you like — they're saved to Notion as `Curated`.

**Generate a post:**

```
Skill: linkedin-post-generator
```

Point it at a `Curated` Posts row (by title) or a LinkedIn URL. It writes the post text and a hero image to `outputs/<slug>.png`, and updates the Notion row to `Image-Ready`. Copy the text and upload the PNG to LinkedIn manually.

## Configuration

Copy `.env.example` to `.env` (gitignored) and fill in your values.

| Env var | Purpose |
|---|---|
| `LINKEDIN_SKILL_RESUMES_DIR` | Markdown resume/experience library used to ground curated topics and anchor experiences. If unset, `linkedin-curator` proceeds without resume-grounding and warns you. |

## Notes

- v1 is recruiters-only — no multi-audience tone variants.
- Hero images are HTML-rendered only — no AI image generation.
- No auto-publishing or scheduling — you publish manually from the LinkedIn UI.

## License

MIT — see `LICENSE`.
