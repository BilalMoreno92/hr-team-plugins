---
name: skills-gap
description: Compares the skills a role or team needs with the skills people have today, from a role brief, capacity check, job descriptions or self and manager assessments, and returns a skills matrix with current and target levels, the main gaps ranked by impact, and options to close each one (learn, hire, redistribute). Use when the user asks to map skills, find skill gaps or plan capability for a person or team, or says things like "what skills is my team missing", "build a skills matrix for the data team", "compare my report's skills with what the senior role needs" or "where are our capability gaps". Not for workload versus headcount (capacity-check) or the learning plan itself (learning-path).
metadata:
  department: learning-performance
---

# Skills gap

Compare the skills a role or team needs with the skills people show today, so a manager can see which gaps matter most and choose how to close each one: learn, hire, redistribute or accept.

## When to use

- One person against their current role or a role they are growing into (individual mode).
- A team against its goals, a new product, market or tool, or the roles it needs (team mode).
- Finding single points of failure: skills only one person has, or nobody has at the level needed.
- Choosing whether a gap is better closed by learning, hiring or moving work around.

Not for: too much work for too few people (use `capacity-check` in the workforce-planning plugin), the learning plan for a gap (`learning-path`), performance goals (`goal-drafter`) or a performance review (`review-prep`). If the result may feed pay, promotion or redundancy decisions, read Limits and escalation first.

## Inputs

Accept whatever the user has: a `role-brief` from the recruiting plugin (its must-haves and scorecard), job descriptions, team goals, the output of `capacity-check` from the workforce-planning plugin, self-assessments, manager assessments, a skills spreadsheet, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Scope: one person or a team, and which role or roles.
2. The skills needed and, if known, the target level for each: a role brief, job descriptions, team goals or the manager's own list.
3. Evidence of current levels for each person: self-assessment, manager assessment or examples of recent work. Role labels or initials are enough ("Analyst A").
4. What the result is for (development, team planning, a hiring decision) and by when the skills are needed.

**Optional.** Use if given; otherwise leave a visible placeholder like `[target]`. Never invent levels, targets, names or dates.

- Team goals and upcoming changes (a new product, market or tool, a planned departure), to rank gaps by impact.
- A proficiency scale or skills framework the company already uses, to replace the default.
- Time, budget and hiring plans available to close gaps.
- Country, and whether there is a works council or union, only if the result may feed pay, promotion or redundancy decisions.

If the user only wants a quick draft, skip the questions: build the skills list, leave targets as `[target]` and every current level as `[not assessed]`.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From a `role-brief`, take the must-haves and scorecard competencies as the required skills, word for word. From job descriptions or team goals, list the skills each responsibility or goal depends on.
2. **Check the boundary.** If the real problem is too much work for the people available rather than missing abilities, say so and point to `capacity-check` (workforce-planning plugin). If both apply, cover only the abilities part here.
3. **Build the skills list.** 5–8 skills for one person, 6–12 for a team. Name each plainly and define it by what someone does or produces ("writes SQL for ad-hoc analysis", not "data-savvy"). Split vague skills such as "communication" into observable ones, merge duplicates, drop any skill no goal or must-have needs, and note the source of each.
4. **Set the scale and targets.** Use the default 0–4 scale (see Output format) unless the company has its own; the user can edit the definitions. Targets belong to the role, not the person, and reflect what the work needs within the horizon: not every skill needs a 4. Use the user's targets; otherwise leave `[target]`, or on request suggest one per skill with a one-line reason from the source, marked `[suggested]` until the manager confirms it.
5. **Record current levels from evidence only.** Use only the self-assessments, manager assessments and work examples the user gives, and note which. Never infer a level from age, tenure, job history, education, background, nationality, accent, gender, working hours, leave or anything else not job-related. Mark unknowns `[not assessed]`, treat them as unknown rather than zero, and suggest how to assess: self and manager assessment against the written definitions, then a short conversation with examples, or a review of recent work or a small, bounded work sample. Where self and manager differ by 2 levels or more, show both and suggest agreeing the level from examples.
6. **Work out the gaps.** Gap = target minus current, only where both are known. A level above target is a strength: someone who could mentor, review or document.
7. **Rank the gaps.** Rank skills, never people. Weigh the impact on the team's goals (high, medium or low, and which goal), the size of the gap, when the skill is needed, and risk: flag every single point of failure (only one person at or above target, the bus factor) and every skill nobody has at target. List the top 3–5 gaps and group the rest as "watch".
8. **Give options for each main gap**, with trade-offs in time, cost and risk, never invented figures:
   - **Learn:** who, from which level to which, and roughly how long; build the plan with `learning-path`.
   - **Hire:** when the gap is large, urgent or needs a level nobody is close to; request the headcount with `req-builder` (workforce-planning plugin), then define the role with `role-brief` (recruiting plugin).
   - **Redistribute or pair:** move work to someone who has the skill, pair or shadow, rotate, or document how it is done; this also lowers the bus factor.
   - **Accept:** low impact or rarely needed; say what would make the team revisit it.
   Suggest one option per gap with a one-line reason; the manager decides.
9. **Prepare the views.** In team mode, the full matrix with individual levels is for the manager, and each person should see and discuss their own row. Add the aggregated view (counts per skill, no names) for anything shared more widely.
10. **Check and offer next steps.** Run the bias check in Good practice and list every `[not assessed]` cell and placeholder. Offer a learning plan for the top gaps (`learning-path`), a development goal (`goal-drafter`) or a headcount request (`req-builder`, then `role-brief`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

In individual mode, the matrix has one column for the person plus an Evidence column, and the aggregated view is left out.

```markdown
## Skills gap: [Team or role] ([individual / team] mode)

**Purpose:** [development / team planning / hiring decision] · **Needed by:** [date or horizon] · **Sources:** [role brief, job descriptions, team goals] · **Evidence:** [self / manager / work examples]

### Proficiency scale
| Level | Meaning |
|---|---|
| 0 | None: no experience yet |
| 1 | Basic: needs guidance |
| 2 | Working: independent on routine work |
| 3 | Strong: handles complex work |
| 4 | Expert: teaches others |

### Skills matrix (manager only: individual levels)
| Skill | Why it's needed | Target | [Person A] | [Person B] | At or above target |
|---|---|---|---|---|---|
| [Skill: what it looks like] | [goal or must-have] | [target] | [current] (gap [n]) | [not assessed] | [n] of [N] |

### Main gaps, ranked
| # | Skill | Gap | Impact on goals | Risk | Needed by |
|---|---|---|---|---|---|
| 1 | [Skill] | [who or which role: current → target] | [High / Medium / Low: which goal] | [single point of failure / nobody at target / none] | [date] |

**Watch:** [smaller gaps, or "none"]

### Options to close each gap
**1. [Skill]**
- **Learn:** [who, from → to, how, rough time] → `learning-path`
- **Hire:** [when it makes sense] → `req-builder`, then `role-brief`
- **Redistribute or pair:** [who could take or share the work, pairing, documentation]
- **Accept:** [why the risk may be acceptable, and when to revisit]
- **Suggested:** [option]: [one-line reason]. The manager decides.

### Strengths to share
- [Skill]: [person or role above target] could mentor, review or document for [others]

### Team view to share (no individual levels)
| Skill | Target | At or above target | 1 level below | 2+ levels below | Not assessed |
|---|---|---|---|---|---|
| [Skill] | [target] | [n] | [n] | [n] | [n] |

**Not assessed yet:** [skill and person or role, and how to assess it]
**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

Keep each gap and its options self-contained so they can be pasted straight into `learning-path`.

## Good practice

- **Inclusive language:** describe skills and work, not character. Say "development area", not "weakness"; use role labels and gender-neutral wording.
- **Bias check:** apply the same written definitions and standard of evidence to everyone. Assess skills, not proxies such as degrees, schools, previous employers, years of experience or confidence in meetings. Count transferable skills from other roles, industries, volunteering or caring responsibilities. Don't mark down part-time staff or people back from parental, sick or other leave: assess what they can do, not their hours or recent visibility. Some people underrate themselves and others overrate, so calibrate with examples. Challenge levels that follow similarity, closeness or recency rather than evidence.
- **Development first:** present the matrix as a tool to grow the team, tell people what it is for, and let each person comment on their own row before it is used.
- **Privacy:** collect only roles, skills, levels and the evidence behind them; suggest initials or role labels; leave out health, family or other personal reasons behind a gap. Share individual rows only with the person and their manager. In very small teams (fewer than about 5 people), even counts can identify someone: share the role-level targets and gaps instead.

## Limits and escalation

- Using skills assessments in decisions about pay, promotion, performance ratings or redundancy depends on jurisdiction, contracts and any collective agreement. When the result may be used that way, add one line: "Rules on using skills assessments for pay, promotion or redundancy decisions depend on country and contract; check with HR or an employment lawyer first." Give no legal conclusions.
- A skill required by law, a licence or safety rules is a compliance gap, never "accept": flag it and point to the relevant specialist.
- Recommend an employment lawyer or qualified HR specialist when:
  - the matrix may be used to select people for redundancy, or to set or change pay or grades;
  - a works council, union or employee representatives may have rights over introducing a skills framework or assessment system;
  - an assessment points to a performance concern that may need a formal process; keep it out of the matrix;
  - a gap is linked to disability or health, or someone needs adjustments to learn or be assessed (involve occupational health where available);
  - someone disputes their assessment or raises discrimination.
