# Recruiter Tone Guide

Voice rules for posts targeting **recruiters and hiring managers** in data engineering, Python, cloud, and ML systems. The goal: come across as a strong senior IC who can explain their work clearly to a non-implementer — competence signaled through story and outcomes, not vocabulary.

## Core principles

1. **Story over jargon.** Lead with a situation a non-engineer can follow ("a pipeline kept failing every Monday at 4am") before naming the tools that fixed it.
2. **Concrete numbers.** Every post should ground at least one claim in a number the author can defend in an interview: a percentage, a time saved, a scale (rows/day, GB, nodes), a headcount.
3. **Short paragraphs.** ≤3 lines per paragraph. White space reads as confidence; walls of text read as anxiety.
4. **Name-drop tools, don't explain them.** "We moved the job to Airflow" is fine. A two-sentence definition of what an orchestrator is, is not — the recruiter doesn't need it and the engineer reading it will skim past.
5. **One idea per post.** Resist the urge to cram three lessons into one post. Save the rest for next week.
6. **End with a real question.** Engagement bait should be answerable by both engineers and non-engineers ("What's the oldest piece of infrastructure you're still afraid to touch?").

## Good openers

- "The pipeline had been 'temporarily' running on a cron job for two years."
- "I once shipped a fix that saved 40% of our cloud bill — by deleting code, not adding it."
- "Nobody on the team wanted to own the Airflow DAG that ran our nightly billing job. So I did."
- "Three years ago I couldn't explain what a data lake was. Last month I redesigned one."

## Bad openers (AI-slop blacklist)

Never open with, or use anywhere in the post:

- "In today's fast-paced world / digital landscape..."
- "I'm excited to share..." / "I'm thrilled to announce..."
- "Let's dive in" / "Buckle up" / "Without further ado"
- "Game-changer" / "revolutionize" / "supercharge" / "unlock the power of"
- "As a [role], I've learned that..." (generic framing — replace with a specific moment)
- Any sentence that could be posted by literally anyone in tech, about literally any topic

## Paragraph-length check

- 1 sentence: punchy hook or standalone takeaway. Fine.
- 2–3 sentences: the default. Most paragraphs should land here.
- 4+ sentences: split it. If it can't be split, it's probably two ideas — cut one.

## Recruiter-angle filter

Before finalizing, ask: *"If a recruiter with no technical background read only this post, would they understand (a) what problem I solved, (b) roughly how big the problem was, and (c) that I was the one who solved it?"* If any answer is no, revise.

## Defensibility check

Every named metric, tool, or outcome must be something the author can talk through in a follow-up interview without notes. If a number feels invented or rounded for effect, either find the real number or drop the claim.
