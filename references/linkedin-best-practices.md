# LinkedIn Post Best Practices

Structural conventions for publish-ready text posts. These are defaults — a runtime source spec passed at invocation may override any of them for that run.

## Length sweet spot

- **Target: 1300–1500 characters** including spaces, hashtags, and the engagement question.
- Below ~900: usually too thin to show real depth (recruiter-angle filter fails).
- Above ~1800: LinkedIn truncates aggressively in-feed ("...see more"); only the first ~3 lines show before the fold, so the hook must work standalone.

## Hook formulas (first 1–2 lines, before the fold)

The first line is the entire post for most readers — it's all that shows before "see more". Use one of:

- **The reveal**: "Everyone on the team thought X. They were wrong." → explain.
- **The number**: "We cut [metric] by [%] — here's how." Numbers stop the scroll.
- **The confession**: "For two years I avoided touching [system]. Last week I rewrote it."
- **The contrarian flip**: "Stop doing [common practice]. Do this instead."
- **The scene**: drop the reader into a specific moment ("3am, pager goes off, the pipeline that 'never fails' just failed.")

Avoid generic questions as openers ("Have you ever wondered...?") — they read as filler, not hooks.

## Structural patterns

### ✅ Bullet pattern (lessons / takeaways)
Use `✅` for things that worked, `❌` for things that didn't. Keep each bullet to one line.

```
✅ Pinned the base image by digest
✅ Multi-stage build, ship only the venv
❌ "Just use slim" — wasn't enough on its own
```

### → Arrow pattern (before/after, transformation)
Use `→` to show a progression or causal chain.

```
1.2GB image → multi-stage build → 180MB image → 85% smaller, faster CI
```

### Numbered steps (explainers, how-to)
Plain `1.` `2.` `3.` — no more than 5 steps. Each step is one line, optionally with one supporting line beneath.

## Overall shape

1. **Hook** (1–2 lines, stands alone before the fold)
2. **Context / stakes** (1 short paragraph — why this mattered)
3. **Body** (✅/→/numbered pattern — the substance)
4. **Recruiter-angle line** (concrete numbers, named tools, business impact — see `recruiter-tone-guide.md`)
5. **Engagement question** (1 line, answerable by engineers and non-engineers)
6. **Hashtags** (on their own line at the end)

## Hashtag conventions

- **3–5 hashtags**, mixed broad + niche:
  - 1–2 broad: `#DataEngineering`, `#Python`, `#CloudComputing`, `#MachineLearning`, `#CareerGrowth`
  - 1–2 niche/tooling: `#Airflow`, `#dbt`, `#Databricks`, `#Snowflake`, `#MLOps`, `#Docker`
  - Optional 1 community/format: `#TechLeadership`, `#BuildInPublic`
- No more than 5 — more reads as keyword-stuffing and suppresses reach.
- Reuse the same hashtag spellings across posts (tracked in the Notion `Posts.Hashtags` multi-select) so they accumulate as a recognizable set on the profile.

## Engagement question patterns

End with a question that:

- Is answerable in one sentence by a comment.
- Doesn't require reading the whole post to answer (so it also works as a stand-alone hook for people who only saw the question via a comment notification).
- Avoids yes/no phrasing — prefer "What's your..." / "How do you..." / "What would you have done..."

Examples:
- "What's the oldest piece of 'temporary' infrastructure you're still running?"
- "How do you decide when a script becomes a pipeline?"
- "What's one optimization that looked small but moved a real number?"

## Formatting notes

- No markdown rendering on LinkedIn — `**bold**` and `_italic_` show as literal asterisks/underscores. Use line breaks, emoji bullets, and ALL CAPS sparingly for emphasis instead.
- Line breaks matter: one blank line between each structural section above for scannability.
- Avoid more than one emoji style per post (e.g., either ✅/❌ or →, not both, unless the template explicitly mixes them).
