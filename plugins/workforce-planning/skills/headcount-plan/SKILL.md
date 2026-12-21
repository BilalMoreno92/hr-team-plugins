---
name: headcount-plan
description: Builds a 12-month headcount plan by quarter from business goals, capacity checks, an org map or a list of hiring requests, and returns prioritised roles with timing, rationale, dependencies and risks, a summary by team and quarter, and an alternative scenario on request. Use when the user asks to plan hiring for the year, prioritise open roles or turn growth plans into headcount, or says things like "build our hiring plan for next year", "which roles should we hire first", "turn our growth targets into a headcount plan" or "how many people do we need by Q4". Not for costing the plan (budget-note) or the approval request for one role (req-builder).
metadata:
  department: workforce-planning
---

# Headcount plan

Turn business goals, capacity gaps and hiring requests into a prioritised 12-month hiring plan by quarter, so founders and managers agree which roles to hire, in what order and why, before anything is costed or approved.

## When to use

- Planning hiring for the next 12 months: annual planning, after a funding round, before a launch or a new market.
- Prioritising a backlog of hiring requests when not every role can be hired at once.
- Turning growth targets, OKRs or a `capacity-check` shortfall into roles and timing.
- Re-sequencing an existing plan after a missed milestone, a known departure or a change in goals.

Not for: costing the plan (use `budget-note`), the approval request for one role (`req-builder`), checking whether a team's workload needs more people (`capacity-check`), designing structure and reporting lines (`org-mapper`) or defining one role (`role-brief` in the recruiting plugin). If the plan reduces, replaces or relocates existing roles, read Limits and escalation first.

## Inputs

Accept whatever the user has: goals or OKRs, the output of `capacity-check` (shortfall or slack by team) or `org-mapper` (current roles, vacancies, gaps, a future structure), managers' hiring requests, a headcount spreadsheet, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The business goals the plan must serve over the next 12 months (revenue, customers, launches, markets), even rough.
2. Current headcount by team: role titles and counts, or an org map. No names needed.
3. The roles under consideration: hiring requests, capacity gaps or the needs the user sees.
4. The start month (the plan then runs 12 months in quarters) and any hard limit: a headcount cap, a hiring freeze until a milestone, or an approval deadline.

**Optional.** Use if given; otherwise leave a visible placeholder like `[time to hire]`. Never invent goals, headcount, dates, salaries or attrition.

- Time to hire per role type and typical notice periods, to set when each role must open.
- Known departures, leave cover or an attrition assumption the user wants included.
- Hiring team capacity: interviewers, recruiter time, how many new starters each manager can onboard per quarter.
- Milestones that gate hiring (funding, a launch, a customer contract) and the alternative scenario wanted, if any.
- Countries or entities where roles could be based, current contractor use, and a `skills-gap` result (learning-performance plugin) showing who could grow into a role.

If the user only wants a quick draft, skip the questions: label quarters Q1–Q4 from `[start month]`, mark derived roles `[proposed]` and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From `capacity-check`, take each team's shortfall and the options it lists; from `org-mapper`, the current roles, vacancies, span issues and gaps; from hiring requests, the role, team, reason and requested start as given.
2. **Check the boundary.** If a team's need rests on no goal or workload evidence, mark the role `[need to confirm]` and suggest `capacity-check`. If new manager layers or reporting lines are unclear, point to `org-mapper`. Keep cost out: set any salaries aside for `budget-note`, and if the limit is a money budget, ask how many roles it covers rather than converting it yourself.
3. **Build the role list.** One row per role, or per group of identical roles ("Support agent ×2"): title, team, level if known, new or backfill, and source. Merge duplicate requests. Plan backfills only for known departures, never guessed ones. If there are goals but no requests, derive the roles the goals need and mark them `[proposed]`.
4. **Tie each role to a reason.** One line linking it to a stated goal or a `capacity-check` gap. A role with no link stays `[rationale needed]` and cannot be a must.
5. **Weigh alternatives before hiring.** For each role, check: redistribute work, a contractor or agency (flag conversion and misclassification risk), automate or stop the work, or an internal move. Record what was considered and why a hire is still needed, or recommend the alternative instead.
6. **Internal mobility first.** Flag roles current employees could grow into, from a `skills-gap` result or the user's notes, as "internal first": post them internally with written criteria, open to every eligible employee, before or alongside the external search. Name roles, never a preferred person; growing into a role may need a `learning-path` (learning-performance plugin).
7. **Prioritise: must, should, could.** Judge each role on impact on goals, risk of not hiring (single point of failure, compliance, customer commitments, a team already overloaded), cost of delay (what slips for each quarter it waits) and bottlenecks (roles that unblock others, such as a manager before their team or a recruiter before volume hiring). Name the criterion that decided each priority. If the musts exceed a headcount cap, say so and show what moves down.
8. **Set timing.** Give each role a target start quarter, then work back: open = start minus time to hire minus notice period, from the user's figures. Without them, state one labelled assumption ("open one quarter before the target start; replace with your own time to hire") and never present it as a benchmark. Flag roles that should already be open.
9. **Map dependencies and risks.** Per role: manager in place, budget approval, desk, equipment or office space, a legal entity or employer of record in the country, and any milestone gate; sequence so no role starts before what it depends on. Note each role's main risk (a milestone gate, dependence on another hire, hard to fill if the user says so) and plan-level risks: hires bunched in one quarter, reliance on one funding event, manager spans after hiring.
10. **Check hiring team capacity.** Per quarter, compare roles open and starters per manager with the interviewer, recruiter and onboarding limits the user gives. Without limits, list starters per manager per quarter and ask whether that is realistic. Stagger openings or starts where load piles up.
11. **Summarise by team and quarter:** start headcount, hires and known departures each quarter, end headcount. Include attrition only if the user gives it or accepts a labelled assumption; otherwise write "no attrition assumed".
12. **Add an alternative scenario only when asked:** conservative (musts only, later starts), accelerated (should roles brought forward) or trigger-based ("hire X only after milestone Y"). Show only what changes from the base plan. Otherwise offer it in one line.
13. **Check and offer next steps.** Run the bias check in Good practice and list every placeholder and assumption. Offer to cost the plan (`budget-note`), write the approval request for a role (`req-builder`), define a role (`role-brief` in the recruiting plugin) or plan internal growth (`skills-gap`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Headcount plan: [Company or team], [start month]–[end month]

**Goals served:** [goal 1; goal 2] · **Sources:** [goals / capacity-check / org map / hiring requests] · **Limits:** [headcount cap, freeze or milestone gate, or "none given"]
**Timing:** [time to hire and notice periods given by the user] or [assumption: each role opens one quarter before its target start; replace with your figures]

### Roles, prioritised
| # | Role | Team | Level | New / backfill | Priority | Open | Start | Internal first |
|---|---|---|---|---|---|---|---|---|
| 1 | [Role] | [Team] | [level] | [New / Backfill] | [Must / Should / Could] | [Qn] | [Qn] | [Yes: post internally / No] |

### Role details
**1. [Role], [Team]**
- **Rationale:** [goal or capacity-check gap it serves]
- **Priority because:** [impact on goals / risk of not hiring / cost of delay / bottleneck]
- **Dependencies:** [manager in place / budget approval / space / entity in country / milestone / none]
- **Alternatives considered:** [redistribute / contractor / automate / internal move]: [why a hire is still needed]
- **Risks:** [main risk and mitigation]

### Summary by team and quarter
| Team | Start | Q1 | Q2 | Q3 | Q4 | End |
|---|---|---|---|---|---|---|
| [Team] | [n] | +[n] / −[n] | +[n] | +[n] | +[n] | [n] |
| **Total** | [n] | +[n] | +[n] | +[n] | +[n] | [n] |

**Departures and attrition:** [known departures and labelled assumptions, or "no attrition assumed"]

### Hiring team capacity
| Quarter | Roles open | Starters | Starters per manager | Interviewers and recruiter | Load |
|---|---|---|---|---|---|
| Q1 | [n] | [n] | [Manager role: n] | [who] | [OK / stretched: what to change] |

### Plan-level risks
- [Risk]: [mitigation]

### Alternative scenario: [conservative / accelerated / trigger-based] (only if requested)
| Change from base plan | Role(s) | Trigger or reason | Effect on end headcount |
|---|---|---|---|
| [Delay / bring forward / gate] | [Role] | [milestone or reason] | [+/−n in Qn] |

**Not in this plan:** costs (→ `budget-note`) and per-role approval (→ `req-builder`).
**Open questions:** [list, or "none"]
**Placeholders and assumptions to confirm:** [list every one, or "none"]
```

Keep each role's details self-contained so they can be pasted straight into `req-builder` or `budget-note`.

## Good practice

- **Inclusive language:** describe roles by the work and outcomes they own, with gender-neutral titles; avoid coded words such as "young team" or "digital native".
- **Bias check:** plan roles around work and goals, never around assumptions about age, gender, family plans, health, nationality or who "fits". Don't treat parental or other leave, part-time or flexible working as a reason to replace someone; plan leave cover as temporary. Check that "internal first" roles are open to every eligible employee, including part-time staff and people on leave, and that criteria are written before anyone applies.
- **Privacy:** work with roles and counts, not names. Leave out the reasons behind departures, performance or health. A plan that shows a backfill for someone who has not announced leaving, or an unannounced team change, stays with the people who need it.
- **Honesty:** if the musts exceed the cap, the timing ignores time to hire, or the hiring team cannot absorb the load, say so plainly.

## Limits and escalation

- Hiring in a new country, fixed-term versus permanent contracts and contractor status depend on jurisdiction. Where the plan touches them, add one line: "Rules on [hiring in country / fixed-term contracts / contractor status] depend on jurisdiction; check before committing dates." Give no legal conclusions.
- Recommend an employment lawyer or qualified HR specialist when:
  - the plan reduces, replaces, merges or relocates existing roles: keep those roles out of the plan until advice is taken on consultation and notice, and announce any change with `change-message` (employee-comms plugin) only after legal review;
  - a role would be based in a country where the company has no entity or employees yet: use the international-hiring plugin (`location-brief`) and specialist advice before setting a start date;
  - the plan converts contractors to employees or relies on long-term contractors doing core work;
  - fixed-term or temporary roles are renewed repeatedly or used for permanent work;
  - a works council, union or employee representatives may have rights to be informed or consulted on the plan.
