---
name: goal-drafter
description: Drafts 3 to 5 performance goals and one development goal for an employee or team from a 90-day plan, role brief, team priorities or rough notes, and returns SMART goals by default or OKRs if the company uses them, each with measures, timeline, alignment to team priorities and check-in points. Use when the user asks to write, set, improve or align goals or objectives, or says things like "help me write goals for my team member", "turn these priorities into SMART goals", "draft OKRs for next quarter" or "make these objectives measurable". Not for the 30-60-90 day onboarding plan (90-day-plan) or preparing the formal review (review-prep).
metadata:
  department: learning-performance
---

# Goal drafter

Draft 3 to 5 performance goals and one development goal for an employee or a team, ready for the manager and the employee to discuss, agree and track through the period.

## When to use

- Setting goals for the next quarter, half-year or year, for example once onboarding ends, from the day-90 outcomes of a 30-60-90 plan.
- Turning team or company priorities, a role brief's success criteria or rough notes into SMART goals, or into OKRs if the company uses them.
- Improving existing goals: making them measurable, cutting them to the few that matter or aligning them with team priorities.
- Setting shared goals for a team.

Not for: the 30-60-90 day onboarding plan (use `90-day-plan` in the onboarding plugin), preparing the formal review (`review-prep`), a learning plan for the development goal (`learning-path`), ongoing feedback on progress (`feedback-notes`) or goals in a formal improvement plan (see Limits and escalation).

## Inputs

Accept whatever the user has: the day-90 outcomes of `90-day-plan`, the success criteria of `role-brief` (recruiting plugin), team OKRs or priorities, last period's goals and how they went, the manager's notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Who the goals are for: role title, team and level, and whether they manage people; or the team, for team goals.
2. The period the goals cover (quarter, half-year or year) and when it starts.
3. What the goals should serve: team or company priorities, day-90 outcomes, success criteria, or the manager's notes on what matters most this period.
4. Working pattern: full-time or part-time hours and any agreed adjustment that changes the pace (no need to say why); for a team, its size.

**Optional.** Use if given; otherwise leave a visible placeholder like `[target]`. Never invent targets, baselines, metrics, dates or priorities.

- Format: SMART goals by default. Use OKRs only if the user says the company uses them; team OKRs pasted as input are a reason to offer the OKR version, not to switch without asking.
- Baselines, targets and deadlines the user already has, and the check-in rhythm (1:1s, review dates).
- Last period's goals and results, the employee's own goal ideas or career interests, and `skills-gap` or `learning-path` output for the development goal.
- Company stage and size, team size and the manager's role.
- Bonus, commission or a formal improvement process: never ask about them. If the user mentions one, follow Limits and escalation.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. Reuse the wording of given priorities, day-90 outcomes and success criteria. If the user pastes goals to improve, keep their intent and note in one line what changed. If the user describes performance concerns or asks for goals for an improvement plan, flag it before drafting (see Limits and escalation).
2. **Link to priorities.** List the team or company priorities exactly as given and number them. Each performance goal supports at least one. If none are given, use `[team priority]` and say alignment can't be checked until it is filled. If there are more priorities than goals, ask which matter most instead of adding goals.
3. **Choose 3 to 5 performance goals.** Mix outcome goals (a result delivered) with behaviour goals (an observable way of working, such as "share a written status update with stakeholders every Friday") where useful. Keep each within the person's control: if a goal depends mainly on others (another team's delivery, a budget decision, the market), rewrite it around the person's own contribution and list the dependency under support. For a team, write shared goals with a lead role for each.
4. **Write each goal.**
   - **SMART (default):** specific, measurable, achievable, relevant and time-bound, in one sentence: verb + what + measure + by when.
   - **OKRs (only if the company uses them):** one objective (qualitative, one sentence) with 2–4 key results (measurable outcomes, not tasks). Follow the company's own convention on scoring and stretch targets; don't invent one.
   - For every goal add: why it matters (the priority it supports), measures, timeline with milestones, dependencies and support needed, and check-in points. Use numbers only as given; otherwise write a measurable placeholder such as `[metric]: [baseline] → [target]`. Express timing relative to the period ("by week 6", "by end of month 2") and leave calendar dates as placeholders unless given.
5. **Add one development goal.** A skill or capability the person wants or needs to build, linked to the role, a performance goal or their career interests, with how they'll learn it and what will show progress. Keep it separate from the performance goals so learning isn't penalised, and offer `learning-path` to plan it.
6. **Adapt to role and working pattern.**
   - **Level:** junior roles get a narrower scope and more support; senior roles own outcomes across a wider area.
   - **People managers:** include at least one goal about leading their team, written as behaviours (regular 1:1s, development conversations, hiring, delegation), not as team scores they can't control alone.
   - **Part-time hours or agreed adjustments:** scale volume and timing to the hours available; the standard of the work stays the same. Say what you scaled.
7. **Plan the check-ins.** Regular 1:1s, a mid-period progress check and an end-of-period review. Each covers progress against the measures, blockers, support, and changing a goal if priorities change (record the change and when). Dates stay placeholders unless given.
8. **Run the quality check.** Fill the table in the output: specific, measurable, within their control, aligned, realistic for the period and hours. Fix any "No" or explain it, then run the bias check in Good practice.
9. **Close with co-creation and next steps.** Remind the user the goals are a draft to agree with the employee, not to impose. List placeholders and open questions, then offer to log feedback on progress (`feedback-notes`), prepare the end-of-period review (`review-prep`) or plan the development goal (`learning-path`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Write to both people: "you" is the employee (or the team), "we" is the manager and the employee.

```markdown
## Goals: [Job title, or team] · [Period]

**Team:** [Team] · **Manager:** [Manager role] · **Period:** [start] – [end] · **Working pattern:** [hours, work model, any adjustment to pace] · **Format:** [SMART goals / OKRs]

**Priorities these goals support** (as given):
1. [Priority]
2. [Priority]

This is a draft for us to discuss and agree together. We'll review progress at every check-in and adjust the goals if priorities change.

### Goal 1: [Short title] · [Outcome / Behaviour]
- **Goal:** [Verb + what + measure + by when]
- **Why it matters:** supports priority [n]: [how]
- **Measures:** [metric]: [baseline] → [target]
- **Timeline:** [milestone] by [week or date] · [milestone] by [week or date]
- **Dependencies and support:** [what's needed, from whom (role titles)]
- **Check-ins:** [when progress is reviewed]

[Goals 2 to 5: same fields. For OKRs, replace Goal and Measures with "Objective: [one sentence]" and "Key results: KR1 to KR4, each [metric] from [baseline] to [target] by [when]".]

### Development goal: [Short title]
- **Goal:** [Skill or capability to build, by when]
- **Why it matters:** [link to the role, a goal above or career interests]
- **How:** [practice, mentoring, peer learning, course, or "plan with learning-path"]
- **Evidence of progress:** [what will show it]
- **Support:** [time, budget, mentor, or "to confirm"]

### Quality check
| Goal | Specific | Measurable | Within their control | Aligned | Realistic for period and hours | Note |
|---|---|---|---|---|---|---|
| 1 | [Yes/No] | [Yes / placeholder] | [Yes/No] | [Priority n] | [Yes/No] | [fix or reason] |

### Check-ins
| When | Date | Focus |
|---|---|---|
| Regular 1:1 | [rhythm] | Progress, blockers, support |
| Mid-period | [date] | Progress against the measures; adjust goals if priorities changed |
| End of period | [date] | Results and evidence for the review |

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Inclusive language:** plain, gender-neutral wording; describe the work and the results, not the person.
- **Bias check:** set comparable expectations for comparable roles and levels, whatever the person's background, age, gender, disability, caring duties or part-time status. Never write goals about personality, "attitude" or "culture fit"; turn a concern into an observable behaviour or leave it out. No goals that touch protected characteristics, health or family plans, or that need availability beyond the contract (evenings, weekends, travel the role doesn't require). Part-time hours and agreed adjustments change the pace, not the standard.
- **Co-create, don't impose:** the manager drafts or the employee proposes, they discuss each goal together, the employee suggests at least one goal and owns the development goal, and both keep the same agreed version. Goals people help set tend to be more realistic and better owned.
- **Fewer, clearer goals:** 3 to 5 performance goals cover what matters most this period; routine duties belong in the role description, not in the goals.
- **Privacy:** the goals need only the role, the working pattern and the priorities. Leave out health, family or other personal reasons behind an adjustment and record only what changes. Use names only if the user gives them and wants them in the document.

## Limits and escalation

- If goals are linked to pay, or the company is introducing a target or rating system, add one line: "Rules on tying goals to pay, and on informing or consulting employee representatives (such as a works council) about target or appraisal systems, depend on country and contract; check with HR or an employment lawyer." Give no legal conclusions.
- Recommend an employment lawyer or a qualified HR or compensation specialist when:
  - the goals decide a bonus, commission or other variable pay: draft the goals only, leave payout rules, weightings and eligibility out, and have the plan checked;
  - the goals are part of a formal improvement process, a warning or a capability procedure, or will be used to fail probation or end employment: don't draft an improvement plan (PIP) or "improvement goals"; stop and escalate;
  - the company is rolling out a company-wide target, rating or performance system where employee representatives may have rights;
  - the employee needs adjustments for disability or health that affect their goals (involve occupational health where available);
  - the employee raises discrimination, harassment or another complaint during goal setting.
