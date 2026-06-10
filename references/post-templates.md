# Post Templates

Five templates for `Posts.Template`. Each entry: structure outline, when to use, and the recruiter-angle hook — the specific thing this template format is good at signaling to a non-technical reader.

---

## 1. Lessons-learned

**When to use:** A specific incident, mistake, or hard-won insight from real project work. The most versatile template — default when unsure.

**Structure:**
1. Hook: name the mistake or surprise directly ("I shipped a config change that took down staging for 40 minutes.")
2. Context: what was the situation, what was at stake (1 short paragraph).
3. ✅/❌ bullet list: what went wrong vs. what fixed it.
4. The lesson, stated plainly in one sentence.
5. Recruiter-angle line: scale/impact (how many users, how much downtime, how it changed process going forward).
6. Engagement question: "What's a mistake that taught you more than any tutorial?"

**Recruiter-angle hook:** Shows self-awareness, ownership of failure, and ability to turn an incident into a process improvement — exactly what hiring managers probe for in "tell me about a time you failed" interviews.

---

## 2. Explainer

**When to use:** Breaking down a concept, tool, or technique the author understands deeply, for an audience that doesn't need the deep version.

**Structure:**
1. Hook: a relatable framing of the problem the concept solves (not the concept's name).
2. Numbered steps (3–5) or → arrow chain showing the core idea simply.
3. One concrete example from the author's own work.
4. Recruiter-angle line: where/why this matters in production, with a number if possible (e.g., "this is the difference between a 200MB and 1.2GB image").
5. Engagement question inviting others' approaches to the same problem.

**Recruiter-angle hook:** Demonstrates the ability to communicate technical depth simply — a strong signal for senior/lead roles where mentoring and stakeholder communication matter.

---

## 3. Career-story

**When to use:** A milestone, transition, or reflection on growth (new role, promotion, anniversary, "X years in tech" type post).

**Structure:**
1. Hook: a contrast — where the author started vs. where they are now, stated as a fact not a brag ("Three years ago I couldn't explain what a data lake was. Last month I redesigned one.")
2. 2–3 short paragraphs of narrative: the turning point, what changed, who/what helped.
3. One concrete project or outcome that anchors the growth claim.
4. Recruiter-angle line: explicitly name the skills/tools gained and the kind of work the author is now positioned for.
5. Engagement question: invite others to share their own pivot/growth moment.

**Recruiter-angle hook:** Career-story posts are the most directly "I am looking for / open to opportunities" signal without saying so — recruiters read growth trajectory as a proxy for trajectory potential.

---

## 4. Contrarian

**When to use:** The author disagrees with a common practice or "best practice" based on direct experience — used sparingly (high engagement, but only credible with a real anchor experience).

**Structure:**
1. Hook: state the contrarian claim directly and confidently ("Stop using `latest` tags in production. I learned this the hard way.")
2. Brief acknowledgment of why the common practice exists / seems reasonable (shows the author isn't dismissing it from ignorance).
3. The specific experience that changed the author's mind — concrete, with numbers.
4. The alternative practice, stated as a clear recommendation.
5. Recruiter-angle line: frame as judgment/experience, not just opinion.
6. Engagement question that invites pushback ("Disagree? Tell me why.") — contrarian posts should welcome debate.

**Recruiter-angle hook:** Signals independent judgment and willingness to hold a position — useful for senior roles, but pair with a real anchor experience so it doesn't read as posturing.

---

## 5. Project-recap

**When to use:** Summarizing a completed project, migration, or build — good for portfolio-style visibility.

**Structure:**
1. Hook: the outcome stated as a number or transformation ("We cut our BigQuery spend by 35% without losing a single query's performance.")
2. Context: what the project was, why it existed (1 short paragraph).
3. → arrow chain or before/after stack: the key technical moves, in order.
4. 1–2 named tools/technologies with their specific role (not a tech-stack dump — only what mattered).
5. Recruiter-angle line: team size, timeline, and the business outcome (cost, speed, reliability).
6. Engagement question about others' similar projects or trade-offs.

**Recruiter-angle hook:** This is the "show, don't tell" template — pairs especially well with the before/after hero image variant (`hero-image-template.html` Variant A) since it has a natural before/after metric.

---

## Choosing a template

- Default to **Lessons-learned** if the source material doesn't obviously fit another shape.
- **Project-recap** + before/after hero image when there's a clear quantified before/after.
- **Explainer** when the source material is "how X works" rather than "what happened to me".
- **Career-story** sparingly — once every several posts, tied to a real milestone.
- **Contrarian** sparingly — only when there's a specific experience to back the claim, never just an opinion.
