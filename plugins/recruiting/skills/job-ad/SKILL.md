---
name: job-ad
description: Writes an inclusive, bias-checked job ad for one open role from a role brief, rough notes or an old posting, and returns a full ad, a short version for social media and job boards, and a language check. Use when the user asks to write, draft, rewrite, review or improve a job ad, job posting, job listing, vacancy notice or careers-page post, or says things like "turn this role brief into a job ad", "make this posting more inclusive", "we need to advertise a backend engineer role" or "write a LinkedIn post for this opening". Not for defining the role itself (role-brief) or for messages to individual candidates (outreach-writer).
metadata:
  department: recruiting
---

# Job ad

Turn what the user knows about one open role into a job ad that is clear, honest, inclusive and ready to publish.

## When to use

- Writing a new job ad from a role brief, intake notes, an old ad or a short description.
- Rewriting or reviewing an existing ad for clarity, inclusivity, length or inflated requirements.

Not for: deciding scope, level or must-haves from scratch (use `role-brief`), choosing where to find candidates (`sourcing-plan`), or messages to specific people (`outreach-writer`).

## Inputs

Accept whatever the user has: the output of `role-brief`, pasted notes, an old ad, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Job title and team.
2. What the person will do: 3–6 main responsibilities or outcomes.
3. Must-have requirements, kept to what is truly needed to do the job.
4. Location and work model (on-site, hybrid or remote; allowed countries or time zones).

**Optional.** Use if given; otherwise leave a visible placeholder like `[salary range]`. Never invent facts about the company, pay or benefits.

- Company name, what it does, stage and size.
- Nice-to-have skills.
- Salary range, benefits, equity. Recommend publishing the range: it improves applications and some jurisdictions require it.
- Contract type, hours, seniority, reporting line, start date.
- Hiring process steps and timeline.
- Tone (default: warm, direct, plain language), publishing channel and ad language (default: the language the user writes in).

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items.
2. **Challenge the requirements.** Separate must-haves from nice-to-haves and aim for 5 or fewer must-haves. Flag degree requirements, fixed years of experience, "native speaker", and physical or availability requirements that are not essential to the job. Suggest skills-based alternatives.
3. **Draft the full ad** with the template below. Lead with what the person will do and why it matters, not company boilerplate. Use "you" and "we", short sentences, no internal jargon or acronyms.
4. **Write the short version** (600 characters or fewer) for social posts and job boards with tight limits.
5. **Run the language check** and report what you changed or recommend changing.
6. **Offer adjustments:** tone, length, another language, another channel.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Full ad

**[Job title]** · [Team] · [Location / work model] · [Contract type]

**About us**
[2–3 sentences: what the company does, for whom, why it matters.]

**The role**
[2–3 sentences: why this role exists now and the impact it will have.]

**What you'll do**
- [4–6 bullets, verb first, focused on outcomes]

**What you'll need**
- [5 or fewer genuine must-haves]

**Nice to have**
- [Up to 4 bullets, clearly optional]

**What we offer**
- [Salary range] · [key benefits] · [flexibility] · [growth]

**Our hiring process**
[Steps and expected timeline.]

**How to apply**
[One clear action. Offer reasonable adjustments during the process and say how to request them.]

If you meet most but not all of the requirements, we'd still love to hear from you.

[One-sentence equal opportunity statement, or the company's own if provided.]

## Short version
[600 characters or fewer: title, one-line pitch, 2–3 key points, location/work model, salary range, how to apply.]

## Language check
| Original | Suggestion | Why |
|---|---|---|
| ... | ... | ... |

**Placeholders to fill:** [list every placeholder left in the ad, or "none"]
```

If the language check finds nothing, say so in one line instead of the table.

## Good practice

- **Inclusive wording:** gender-neutral titles and pronouns; avoid gender-coded words ("rockstar", "ninja", "dominant", "aggressive") and age-coded ones ("young team", "digital native", "recent graduate" outside genuine entry-level programs). Use "fluent in" or "professional proficiency in" instead of "native speaker".
- **Requirements creep** discourages qualified people, especially from under-represented groups. Cut anything a strong hire could learn in the first months.
- **Privacy:** do not ask applicants for a photo, date of birth, marital status, nationality or other personal data that is not needed to assess the application. Ask about right to work only if relevant, and only as a yes/no question.
- **Accessibility:** plain language, headings and bullets, no key information only in images.
- **Honesty:** describe real pay, perks and working conditions; no inflated promises.

## Limits and escalation

- Rules on job ads differ by country and region: pay transparency, mandatory statements, language requirements, restrictions on age or gender references, wording about work permits or visa sponsorship. When the location is known, add one line: "Check local job-ad requirements for [country/region] before publishing." Do not state legal conclusions.
- Recommend review by an employment lawyer or qualified HR specialist when the ad relies on a genuine occupational requirement (for example a role restricted by sex, age or health), mentions visa sponsorship, or is for a regulated profession.
