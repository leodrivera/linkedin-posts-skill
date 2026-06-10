# Build Report — LinkedIn Posts Skill

**Date:** 2026-06-10
**Status:** Build complete

## Summary

Implemented the full repository per the approved design: two Claude Code skills (`linkedin-curator`, `linkedin-post-generator`) sharing a Notion-orchestrated pipeline, a Playwright-based hero-image renderer, and shared reference docs. All files from the design's repository-layout manifest were created.

## Files created

| File | Purpose | Status |
|---|---|---|
| `README.md` | Repo overview, install, usage | ✅ |
| `LICENSE` | MIT | ✅ |
| `.gitignore` | `.venv/`, `outputs/*.{png,html}`, `.firecrawl/`, `__pycache__/` | ✅ |
| `pyproject.toml` | uv-managed, single dep `playwright` | ✅ |
| `install.sh` | `uv sync` + `playwright install chromium` + symlinks into `~/.claude/skills/` | ✅ |
| `references/recruiter-tone-guide.md` | Voice rules, good/bad openers, AI-slop blacklist | ✅ |
| `references/linkedin-best-practices.md` | Hook formulas, structure patterns, length/hashtag/engagement conventions | ✅ |
| `references/post-templates.md` | 5 templates (Lessons-learned, Explainer, Career-story, Contrarian, Project-recap) | ✅ |
| `references/notion-setup.md` | Idempotent MCP bootstrap protocol + DDL for both DBs + Resolved IDs cache block | ✅ |
| `references/hero-image-template.html` | Parameterized 1080×1080 blueprint template, 2 middle-section variants | ✅ |
| `scripts/render_hero.py` | Playwright HTML→PNG renderer, asserts 2160×2160 output | ✅ |
| `skills/linkedin-curator/SKILL.md` | Curator sub-skill | ✅ |
| `skills/linkedin-post-generator/SKILL.md` | Generator sub-skill | ✅ |
| `outputs/.gitkeep` | Placeholder for generated artifacts dir | ✅ |

## Verification

### Renderer smoke test (design Verification §1)

```
uv sync
uv run playwright install chromium
uv run python scripts/render_hero.py references/hero-image-template.html outputs/_smoke.png
file outputs/_smoke.png
```

Result: `outputs/_smoke.png: PNG image data, 2160 x 2160, 8-bit/color RGB, non-interlaced` ✅

Visual check confirmed: registration corners, DM Sans headline, Fira Code tag/labels, terracotta/sage palette, `.list-mid` Variant B centered correctly in the middle row, footer 3-up grid and footnote all render as designed. Smoke artifact removed after verification (gitignored).

### Not run (require live MCP / user interaction)

- **First-run Notion setup idempotency** (design Verification §2) — requires live `mcp__claude_ai_Notion__*` calls inside a skill invocation; `references/notion-setup.md` Resolved IDs block is `<unset>`, ready for first real invocation.
- **Curator dry-run** (§3), **Generator end-to-end** (§4), **One-off LinkedIn URL** (§5), **Tone gate** (§6) — these are skill-invocation smoke tests per the design's own instructions ("run manually after build"); require a live Claude Code session with Notion MCP and should be exercised by actually invoking `Skill: linkedin-curator` / `Skill: linkedin-post-generator`.

## Notes / deviations from design

- None. Schema, file layout, frontmatter, install steps, and renderer behavior match the design document as written.
- `uv sync` produced `uv.lock` (not listed in the design manifest but expected/standard for a uv-managed `pyproject.toml`); left tracked.

## Next steps

1. Run `./install.sh` to symlink both skills into `~/.claude/skills/`.
2. Invoke `Skill: linkedin-curator` once to trigger the Notion first-run setup (creates `Inspirations` + `Posts` DBs, wires the `Sources ⇄ Used For` relation, writes IDs into `references/notion-setup.md`).
3. Run through design Verification checks §3–§6 with real content to validate the end-to-end pipeline and tone gate.
