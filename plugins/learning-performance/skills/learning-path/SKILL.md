---
name: learning-path
description: Builds a personal or team learning path from a skills gap, development goal or role change, and returns a sequenced plan over weeks or months that mixes on-the-job practice, mentoring, peer learning and courses, with milestones, time and budget needs and how progress will be shown. Use when the user asks to plan someone's development, upskill a team or prepare a person for a new role, or says things like "create a learning plan to close these gaps", "how can our junior analyst grow into a senior role", "upskill the support team on the new product" or "plan development for my report this year". Not for finding the gaps (skills-gap) or setting performance goals (goal-drafter).
metadata:
  department: learning-performance
---

# Learning path

Build a realistic, sequenced learning plan for one person or a team that closes 1–3 priority gaps through real work, other people and courses, with milestones that show progress and the time and budget it needs.

## When to use

- Turning a skills-gap analysis into a plan for one person or a whole team.
- Preparing someone for a bigger or different role: a step up in level, an internal move or a new responsibility.
- Upskilling a team on a new product, tool, process or market.
- Planning a person's development for the coming months or year from a development goal or a manager's notes.

Not for: finding or ranking the gaps (use `skills-gap`), setting performance or development goals (`goal-drafter`), preparing a formal review (`review-prep`), ongoing feedback (`feedback-notes`) or a new hire's first three months (`90-day-plan` in the onboarding plugin).

## Inputs

Accept whatever the user has: the output of `skills-gap`, a development goal from `goal-drafter`, a `role-brief` for the target role (recruiting plugin), a manager's or employee's notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Who the path is for: one person or a team, with role title, level and team (role titles are enough).
2. What to develop: the gaps, development goal or target role, ideally with the current and target level for each.
3. The time horizon, and how many hours a week can realistically be protected inside working hours.
4. Working pattern and format needs: full-time or part-time, location or time zone, and any preferred formats or agreed adjustments (no need to say why).

**Optional.** Use if given; otherwise leave a visible placeholder like `[budget]`. Never invent costs, dates, names, course titles or providers.

- Budget, who approves it, and any learning platform, internal training or documentation the company already has.
- People who could mentor, coach or be shadowed (role titles), and upcoming projects that could serve as stretch tasks.
- Specific courses, books, certifications or providers the user wants to include.
- A deadline or trigger (a product launch, a planned move), and the country of employment if mandatory training, a training-cost repayment clause or learning outside working hours comes up.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. Reuse the gaps, levels and priorities from a `skills-gap` output, or the target from a `goal-drafter` development goal, as given.
2. **Prioritise 1–3 gaps.** If more are given, rank them by impact on the role or team, urgency and how they build on each other; plan the top 1–3 and park the rest under "Later". Write each target as something the person or team will be able to do at work ("runs a customer demo alone"), not "understands X".
3. **Set the phases.** Default: **Foundations** → **Practice** → **Apply and share**. Fit their length to the horizon (for example about a month each over a quarter, longer over six to twelve months). For part-time hours or agreed adjustments, lighten the load or stretch the phases, and say which you chose.
4. **Mix the ways of learning.** Use roughly 70/20/10 as a guide, not a rule:
   - **On the job (~70%):** stretch tasks, a real project, a new responsibility, rotating duties, solving a live problem with support.
   - **With others (~20%):** mentoring, coaching, shadowing, pair work, peer learning groups, feedback from a reviewer.
   - **Formal (~10%):** courses, workshops, reading, internal docs, practice exercises.
   Use more formal learning early for brand-new skills and move to the job sooner for people building on experience. Each phase mixes at least two types.
5. **Describe resources by type, not by name.** Write "an introductory course on [topic]", "internal docs on [process]" or "pair with [role] on [task]". Name a specific course, book, provider, certification or URL only if the user provided it, or if the environment can search and you cite the source next to it. Never invent or recall named resources from memory; use `[course to choose]` instead.
6. **Set one milestone per phase** that shows evidence of progress: a deliverable, a demo, real work reviewed by a mentor, or teaching others. Say who reviews it and by when (`[date]`). Milestones show learning; they are not pass/fail tests.
7. **Add up time and budget.** Show protected hours per week inside working hours and the total per phase. List budget lines (fees, events, tools, mentor or cover time) as `[cost]` unless given, with `[approver]`. If the plan does not fit the time available, cut scope or stretch the horizon rather than overload.
8. **For a team,** build a shared core for everyone plus short tracks by current level; use people who already have the skill as peer teachers, with time set aside for it; stagger sessions so the team's work continues; and offer the same access to everyone in scope.
9. **Check access and fairness.** Offer formats that suit different needs and work patterns: async or recorded sessions with captions, written guides, part-time-friendly schedules, sessions across time zones. Allocate stretch tasks and mentors transparently, not only to whoever asks first or is most visible.
10. **Plan how progress will be shown.** Check-ins every `[2–4]` weeks with the manager or mentor: what was learned, what was applied, blockers, changes to the plan. At the end, compare against the targets using the same levels or evidence as at the start, and agree what comes next.
11. **Check and offer next steps.** List placeholders and open questions, then offer to draft progress check-in agendas, link a development goal to this path with `goal-drafter`, or reassess the gaps with `skills-gap` when the path ends.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Learning path: [Role title, or team name]

**For:** [role title and level, or team roles and size] · **Owner:** [manager role] · **Mentor or coach:** [role, or "to find"]
**Horizon:** [start date] to [end date] · **Protected time:** [hours per week, inside working hours] · **Working pattern:** [hours, location or time zone]

### What this path builds
| Focus | Today | Target: able to… | Why it matters |
|---|---|---|---|
| [Skill or area] | [current level or evidence] | [observable at work] | [role or team need] |

**Later:** [gaps parked for a future path, or "none"]

### Phase 1: Foundations · [weeks 1–N]
| Activity | Type | Format | Time | Who helps |
|---|---|---|---|---|
| [An introductory course on topic] | Formal | [async, captioned] | [h/week] | — |
| [Shadow role on task] | With others | [in person or remote] | [h/week] | [role] |
| [Small stretch task] | On the job | [real work, reviewed] | [h/week] | [role] |

**Milestone:** [deliverable, demo or reviewed work] · reviewed by [role] · by [date]

### Phase 2: Practice · [weeks]
[Same table and milestone.]

### Phase 3: Apply and share · [weeks]
[Same table and milestone, including teaching, documenting or demoing for others.]

### Tracks (team paths only)
| Track | For (role titles or labels) | Adds to the shared core |
|---|---|---|

### Time and budget
| Item | Time | Cost | Approved by |
|---|---|---|---|
| Protected learning time | [h/week × weeks] | — | [manager role] |
| [Course, event, tool or cover time] | [hours] | [cost] | [approver] |

**Total:** [hours] · [budget]

### How progress will be shown
- **Check-ins:** every [2–4 weeks] with [role]: learned, applied, blockers, changes to the plan.
- **Evidence:** the milestones above; at the end, [how the targets are reassessed].

### Formats and access
[Async or captioned options, part-time or time-zone arrangements, agreed adjustments; or "standard formats, agreed with the learner".]

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Inclusive language:** plain, gender-neutral wording; no assumptions about who is "a natural" at a skill or too junior, senior or old to learn something new.
- **Bias check and equal access:** offer development, stretch work and mentors on the same terms whatever someone's gender, age, ethnicity, disability, caring duties, part-time or remote work, or background. In a team, check that paths aren't offered only to the most visible or vocal people.
- **Don't overload:** 1–3 gaps at a time, protected time inside working hours, and other work reduced to make room if needed. Learning squeezed on top of a full workload rarely sticks.
- **Shared ownership:** the learner reviews the draft, adds their own interests and picks formats that suit them; the manager protects the time.
- **Development, not evaluation:** keep the path and its milestones separate from ratings, pay and promotion decisions unless the company has a stated policy linking them.
- **Privacy:** the path needs only role titles, the gaps, the working pattern and format needs. Leave out health or family reasons behind an adjustment; in team paths, label people by role or "Person A" unless names are needed.

## Limits and escalation

- If mandatory training, learning outside working hours or paying back training costs comes up, add one line: "Rules on mandatory training, training time and training-cost repayment depend on country and contract; check them with HR or an employment lawyer." Give no legal conclusions.
- Recommend an employment lawyer or qualified specialist when:
  - a training repayment, clawback or retention agreement is proposed (for example paying back course fees on leaving);
  - the training is mandatory or regulated (health and safety, licences, professional or compliance training): involve the responsible specialist, as this skill does not define legal content, hours or frequency;
  - the path is tied to pay, promotion, probation or continued employment, or is part of a formal improvement plan;
  - the learner needs adjustments for disability or health (involve occupational health where available);
  - someone raises unequal access to development, discrimination or another complaint.
