---
name: role-brief
description: Turns a hiring request, intake notes or an approved headcount request into a clear brief for one open role, and returns the role's purpose, level, responsibilities, must-have and nice-to-have requirements, 90-day success criteria and an interview scorecard of competencies. Use when the user asks to define, scope or clarify a role before hiring, run a hiring manager intake or build a hiring scorecard, or says things like "help me define this role", "what should we look for in a first sales hire", "turn the hiring manager's notes into a role brief" or "create a scorecard for this position". Not for approving new headcount (req-builder) or writing the public posting (job-ad).
metadata:
  department: recruiting
---

# Role brief

Turn a hiring need into a shared, written definition of one role and how candidates will be assessed, so the hiring manager, recruiter and interviewers agree before anyone is contacted.

## When to use

- Defining or scoping a new or replacement role before writing an ad or sourcing.
- Running a hiring manager intake, or tidying intake notes into a brief.
- Building an interview scorecard of competencies for a role.

Not for: getting approval or budget for new headcount (use `req-builder`), writing the public posting (`job-ad`), deciding where to find candidates (`sourcing-plan`), or designing interview stages and questions (`interview-plan` and `question-bank` in the interviews plugin).

## Inputs

Accept whatever the user has: the output of `req-builder`, an approved headcount request, intake notes, an old job description, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Working title and team.
2. Why the role is needed now: the problem it solves, or who is being replaced and what changes.
3. What the person must achieve: main outcomes or responsibilities, even rough.
4. Who the role reports to (a role title is enough) and roughly what level or seniority is expected.

**Optional.** Use if given; otherwise leave a visible placeholder like `[salary band]`. Never invent pay, dates, names or policies.

- Salary band, contract type, hours, location and work model.
- Team size and setup, key collaborators, direct reports if any.
- Target start date and hiring deadline.
- Requirements the hiring manager already has in mind.
- Company stage, size and what the company does.
- Country of employment, if any requirement may be legally sensitive.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. If the user pastes a `req-builder` output, reuse its title, team, reason, level, budget and timing as given.
2. **State the purpose.** In 2–3 sentences: why the role exists, why now, and what would go wrong without it. If the reason is unclear or the role mixes two jobs, say so and suggest splitting or prioritising.
3. **Set level and reporting line.** Describe the expected scope (independent work, ambiguity, influence, people management) rather than relying on a title. Flag a mismatch between the stated level, the outcomes and the band.
4. **Write 4–6 responsibilities as outcomes.** Verb first, focused on results the person owns, not a task list.
5. **Challenge the requirements.** Separate must-haves from nice-to-haves and aim for 5 or fewer must-haves. For each must-have ask: could a strong hire learn this in the first 3 months? If yes, move it. Flag degree requirements, fixed years of experience, "native speaker", specific tool brands, and physical or availability demands not essential to the job; suggest skills-based alternatives.
6. **Define success.** 30/60/90-day or 90-day success criteria that are observable and realistic for a new starter.
7. **Build the scorecard.** 4–6 competencies drawn from the responsibilities and must-haves. For each: what "strong" looks like, evidence to look for, and a 1–4 rating scale. Every must-have should be assessed by at least one competency; drop competencies that test nothing the role needs, and avoid "culture fit".
8. **List open questions** for the hiring manager and every placeholder left.
9. **Offer next steps:** turn the brief into a job ad (`job-ad`), plan sourcing (`sourcing-plan`) or design the interview process (`interview-plan`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Role brief: [Job title]

**Team:** [Team] · **Reports to:** [Manager role] · **Level:** [Level] · **Location / work model:** [Location / work model]
**Contract:** [Contract type, hours] · **Salary band:** [salary band] · **Target start:** [start date]

### Purpose and why now
[2–3 sentences.]

### Level and scope
[Scope of decisions, autonomy, influence, people management.]

### Responsibilities and outcomes
- [4–6 bullets, verb first]

### Requirements
**Must-have** (5 or fewer)
- [Requirement]: [why it is essential on day one]

**Nice-to-have**
- [Up to 4 bullets, clearly optional]

**Requirements moved or reworded:** [what changed and why, or "none"]

### Success criteria
- **By day 30:** [observable result]
- **By day 60:** [observable result]
- **By day 90:** [observable result]

## Interview scorecard

| Competency | What "strong" looks like | Evidence to look for | Linked must-have |
|---|---|---|---|
| [Competency 1] | [Specific behaviour or result] | [Examples, work samples, signals] | [Must-have it covers] |

**Rating scale (each competency):** 1 = no evidence · 2 = some evidence, gaps · 3 = clear evidence, meets the bar · 4 = strong evidence, exceeds the bar

**Open questions for the hiring manager:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

Keep the scorecard table self-contained so it can be pasted straight into `interview-plan` or shared with interviewers.

## Good practice

- **Inclusive language:** gender-neutral title and pronouns; no gender- or age-coded words ("rockstar", "ninja", "digital native", "young and dynamic").
- **Bias check:** requirements and competencies must be job-related and assessable the same way for every candidate. Replace proxies (specific schools, employers, "culture fit", unexplained gaps) with the skill they stand for, and challenge "someone like [named person]".
- **Structured assessment:** score each competency separately against the written definition, before any group discussion.
- **Privacy:** if replacing someone, describe the role, not the person who left or their performance. Leave out names unless needed.
- **Honesty:** if the band, level or timeline look unrealistic for the outcomes, say so plainly.

## Limits and escalation

- Legal limits on job requirements (age, sex, health, nationality, language, criminal records, right to work) and on salary disclosure depend on jurisdiction. When the country is known, add one line: "Check that these requirements are lawful in [country/region] before using them." Do not state legal conclusions.
- Recommend an employment lawyer or qualified HR specialist when the role relies on a genuine occupational requirement, includes background or health checks, involves visa sponsorship, is a regulated profession, or reshapes an existing employee's role.
