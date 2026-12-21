---
name: 90-day-plan
description: Drafts a shared 30-60-90 day plan for one new hire and their manager from a role brief, success criteria or first-week plan, and returns outcomes and learning goals per phase, key relationships, early wins, check-in dates and agendas, and the support needed, aligned with a probation period only when the user mentions one. Use when the user asks to plan a new hire's ramp-up, set early expectations or write a 30-60-90 plan, or says things like "write a 90-day plan for our new account executive", "what should a new manager achieve in their first three months", "set ramp-up milestones for this hire" or "plan the check-ins for the first 90 days". Not for formal performance goals (goal-drafter) or the first-week agenda (first-week).
metadata:
  department: onboarding
---

# 90-day plan

Draft one shared 30-60-90 day plan that a new hire and their manager agree on together, so both know what a good first three months looks like, what support the company gives and when they will check in.

## When to use

- Planning a new hire's ramp-up after the first week, from a role brief, success criteria, a first-week plan or the manager's notes.
- Setting shared, realistic early expectations for an individual contributor or a new people manager.
- Planning the check-ins around days 30, 60 and 90 and what to cover in each.

Not for: formal performance goals, objectives or ratings (use `goal-drafter`, then `review-prep`, in the learning-performance plugin), the agenda for days 1–5 (`first-week`), the manager's own task list (`manager-checklist`) or briefing an onboarding buddy (`buddy-guide`).

## Inputs

Accept whatever the user has: the output of `role-brief` (especially its 90-day success criteria), `first-week` or `welcome-pack`, the manager's notes, an old 30-60-90 plan, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role title, team and level, and whether the new hire will manage people.
2. What success looks like by day 90: the `role-brief` success criteria, or the manager's rough expectations and main responsibilities.
3. The manager's role and the teams or roles the new hire will work with most (role titles are enough).
4. Working pattern: full-time or part-time hours, location or work model, and any agreed adjustment that changes the pace (no need to say why).

**Optional.** Use if given; otherwise leave a visible placeholder like `[check-in date]`. Never invent targets, numbers, dates, names or policies.

- Start date, and the first-week plan if one exists, so this plan picks up where day 5 ends.
- Support already in place: training, tools and access, a buddy, a learning budget, documentation.
- Company stage and size, team size, and direct reports (role titles).
- Probation: never ask about it. Use it only if the user mentions a probation period (see step 9).

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. Reuse `role-brief` success criteria word for word in the matching phase, and start phase 1 where the `first-week` plan ends instead of repeating it.
2. **Set the phases.** Default: days 1–30 **Learn**, days 31–60 **Contribute**, days 61–90 **Own**. Rename them to fit the role (for example Listen, Plan, Lead for a people manager). For part-time hours or an agreed adjustment, scale the size of each outcome to the time available, or stretch the phases if the user prefers, and say which you chose.
3. **Write 2–4 outcomes per phase.** Each one observable (something done, delivered or shown, not "understands X"), realistic for a new starter and within the new hire's control. Build from learning, to contributing with support, to owning an area. Add numeric targets or counts (quota, revenue, tickets, releases, "at least one", "two or three accounts") only if the user gave them; otherwise use `[target, if any]` or `[number]`, with no example figure inside the placeholder. The same applies to early wins and learning goals. Flag criteria that look unrealistic for 90 days.
4. **Add learning goals per phase:** the product or service, customers, processes, tools and the team's ways of working, each linked to how it will be learned (training, shadowing, documentation, a person to ask).
5. **Map key relationships per phase.** Role titles, why each matters and by when to meet them. Phase 1 covers the manager, team, buddy and closest collaborators; later phases widen to other teams, customers or partners.
6. **Pick one or two early wins per phase.** Small, useful, visible contributions the new hire can finish with support, agreed with the manager. They build confidence; they are not a test.
7. **Adapt to the role's scope.**
   - **Individual contributor:** hands-on work early, with review. Junior hires get more guided practice and a smaller scope; senior hires own an area or improve a process by day 90.
   - **People manager:** a listening tour in phase 1 (1:1s with each direct report, peers and key stakeholders); learn how things work before changing them; no big changes to structure, processes or people before about day 60 unless agreed with their own manager; share observations and a proposed plan in phase 2; lead the agreed changes in phase 3.
8. **List the support the company commits to:** manager time (weekly 1:1s), buddy, training, access and tools, budget. Mark anything the user has not confirmed `[to confirm]`; never promise support on the company's behalf.
9. **Plan the check-ins.** Weekly 1:1s throughout, plus check-ins around days 30, 60 and 90. Keep their dates as placeholders unless the user gives them; if only the start date is known, suggest the week of each check-in and mark it `[to confirm]`. Each check-in covers what went well, blockers, feedback both ways and adjusting the plan; day 90 also reviews the outcomes and agrees what comes next. **Probation, only if the user mentions one:** align the check-in dates and criteria with what the user states, add the warning from Limits and escalation, and give no rules or conclusions about probation. If the user does not mention one, do not mention probation at all.
10. **Check and offer next steps.** Confirm the plan reads as shared ("you" and "we"), says it is a guide that can change, and sets the same expectations as for comparable hires. List placeholders and open questions, then offer to turn the day-90 outcomes into formal goals once the ramp-up ends (`goal-drafter` in the learning-performance plugin), list the manager's own actions (`manager-checklist`) or brief a buddy (`buddy-guide`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Write to both people: "you" is the new hire, "we" is the manager and the team.

```markdown
## 90-day plan: [Job title]

**Team:** [Team] · **Manager:** [Manager role] · **Start date:** [start date] · **Working pattern:** [hours, location or work model]

This is our shared plan for your first 90 days. We'll agree on it together and adjust it at every check-in. It's a guide to help you settle in, not a list of formal performance goals.

**By day 90, success looks like:** [1–2 sentences, from the role brief where given]

### Days 1–30: [Learn]
**Outcomes**
- [2–4 observable outcomes]

**Learning goals**
- [What you'll learn]: [how: training, shadowing, documentation, who to ask]

**Key relationships**
- [Role title]: [why it matters] · meet by [week]

**Early wins:** [1–2 small, visible contributions]

### Days 31–60: [Contribute]
[Same four parts: outcomes, learning goals, key relationships, early wins.]

### Days 61–90: [Own]
[Same four parts.]

### Support we commit to
- **Manager time:** weekly 1:1 with [Manager role], [length]
- **Buddy:** [buddy role, or "none"]
- **Training and documentation:** [items, or "to confirm"]
- **Access, tools and budget:** [items, by when]

### Check-ins
| When | Date | Agenda |
|---|---|---|
| Weekly 1:1 | [day and time] | Priorities, blockers, quick feedback both ways |
| Around day 30 | [date] | What went well · blockers · feedback both ways · adjust the plan |
| Around day 60 | [date] | Same, plus progress on the outcomes [people manager: observations and proposed plan] |
| Around day 90 | [date] | Same, plus a review of the outcomes and what comes next |

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

Keep each phase self-contained so the day-90 outcomes can be pasted straight into `goal-drafter`.

## Good practice

- **Inclusive language:** plain, gender-neutral wording addressed to "you"; no jargon or gender- or age-coded words ("rockstar", "young and hungry").
- **Bias check:** set the same expectations as for comparable hires in the same role and level, whatever their background, age, gender, disability, caring duties or route in (referral, internal move). Keep outcomes job-related; don't make success depend on after-hours socialising, travel or availability the role doesn't need. Part-time hours and agreed adjustments change the pace, not the standard.
- **Realistic ramp-up:** a new starter is still learning in month one. Don't fill phase 1 with delivery targets, and say so if the success criteria look like too much for 90 days.
- **Shared ownership:** the manager drafts, the new hire reviews it and adds their own learning goals at the first check-in, and both keep the same version.
- **Privacy:** the plan needs only the role, the working pattern and role titles. Leave out health, family or other personal reasons behind an adjustment and record only what changes (for example "reduced hours in weeks 1–4"). Use names only if the user gives them and wants them in the plan.

## Limits and escalation

- If the user mentions probation, add one line: "Probation rules depend on country and contract; check them with HR or an employment lawyer before relying on these dates." Do not state rules on its length, extension or notice, or say whether anyone passes it.
- Other legal points that may come up (working time, mandatory training, how written plans may be used at work) depend on jurisdiction: say so in one line and give no legal conclusions.
- Recommend an employment lawyer or qualified HR specialist when:
  - the plan is to be used as evidence to end employment, or to fail or extend probation, during or after it;
  - performance concerns appear that may need a formal process (an improvement plan, a warning or a capability procedure); keep them out of this plan;
  - the new hire needs adjustments for disability or health, or the pace changes for those reasons (involve occupational health where available);
  - the new hire raises discrimination, harassment or another complaint at a check-in.
