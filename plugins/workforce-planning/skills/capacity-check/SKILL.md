---
name: capacity-check
description: Compares a team's workload with the people available, from a list of work, estimates and team availability, and returns a capacity table by team or role, the shortfall or slack in hours or FTE, the main pressure points and options to rebalance (reprioritise, redistribute, automate, contract or hire). Use when the user asks whether a team is overloaded, has room for more work or needs another person, or says things like "is my team overstretched", "do we have capacity for this project", "do we have enough people to deliver this roadmap" or "check our support team's workload". Not for skills versus needs (skills-gap) or the hiring plan itself (headcount-plan).
metadata:
  department: workforce-planning
---

# Capacity check

Compare the work a team has to do with the time its people really have, so a manager can see where the team is overloaded or has room, and choose how to rebalance before deadlines slip or people burn out.

## When to use

- Checking whether a team is overloaded, or has room for a new project, client or roadmap.
- Testing whether a plan, launch or busy season fits the people available, period by period.
- Building the evidence for or against another hire before a headcount plan.
- Finding bottleneck roles, single points of failure and peaks before they cause delays.

Not for: missing abilities rather than missing time (use `skills-gap` in the learning-performance plugin), the 12-month hiring plan (`headcount-plan`), the approval request for one role (`req-builder`) or the cost of new roles (`budget-note`). Never for monitoring, scoring or ranking individual productivity: see Good practice.

## Inputs

Accept whatever the user has: a roadmap or project list with time estimates, ticket or request volumes, sprint plans, a team list or roles table (for example from `org-mapper`), or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Scope and period: which team or roles, the period to check (for example next quarter) and what the result is for (new work, priorities, a hiring case or a health check).
2. The work: planned projects with effort estimates, and recurring work (support or ticket volumes with average handling time, on-call, meetings, admin). Hours, days or person-weeks all work; for story points or tickets, the team's own conversion to hours.
3. The people: headcount by role, contracted hours or FTE (including part-time patterns), and the hours of one full-time week.
4. Known changes in availability: planned leave and public holidays as days per role, new joiners with start dates, and leavers with end dates.

**Optional.** Use if given; otherwise use the default assumptions below or a visible placeholder like `[estimate]`. Never invent volumes, hours, estimates, names or dates.

- The team's own overhead, ramp-up or contingency figures, to replace the defaults.
- Fixed deadlines, dependencies on other teams, and work that only one person or role can do.
- Options already ruled in or out (budget for contractors, a hiring freeze, tools to automate).
- Country, and whether there is a works council or union, if the result may lead to changes in hours, contracts or headcount.

If the user only wants a quick draft, skip the questions: use the defaults, mark leave and holidays `[to confirm]` and missing estimates `[estimate]`, and say the result is provisional.

**Default assumptions** (planning placeholders that make the arithmetic work, never benchmarks; replace them with the team's own):

| Assumption | Default | Applies to |
|---|---|---|
| Overhead not listed as work (meetings, admin, interruptions) | 20% of contracted time | Only time not already listed as recurring work |
| New-joiner ramp-up | 25% month 1, 50% month 2, 75% month 3, then 100% | Each new joiner from their start date |
| Contingency on project estimates | 15% | Project estimates, not measured recurring work |
| Utilisation threshold | 85%, sustained for 2 or more periods | The burnout and delivery risk flag |

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. Convert everything to hours per period. If an estimate is missing, ask; if the user wants to go ahead, use a rough figure marked `[assumed]` and based on something they gave (a similar past project, recent volumes). With nothing to base it on, leave `[estimate]`.
2. **Check the boundary.** If work waits because only one person can do it, or nobody can do it at the level needed, part of the gap is abilities: point to `skills-gap` (learning-performance plugin) and cover only the workload part here. If the worry is one person's performance, this is not a capacity question: say so and point to `feedback-notes` (learning-performance plugin).
3. **Choose the level and periods.** Team or role by default; weeks for a sprint or launch, months for a quarter, quarters for a year. Work at individual level only when the user gives workload per person and asks for it.
4. **Build the demand.** For each role and period, list projects (estimate plus contingency) and recurring work (ticket volume × handling time, on-call, meetings, admin, routine operations). Count each kind of time once: as recurring work here or as overhead in supply, never both. Note the source of every figure: user data, user estimate, default or `[assumed]`.
5. **Build the supply.** For each role and period: contracted hours (FTE × full-time hours × working days), minus public holidays and planned leave, minus overhead, adjusted for new joiners' ramp-up and leavers' end dates (allow time for handover). Each person's contracted pattern is their full availability. Record only availability, never the reason for leave or reduced hours.
6. **Calculate the gap.** Gap = available − demand, in hours and FTE (positive = slack, negative = shortfall). FTE = hours ÷ the net hours one full-time person is available in that period, so −1.0 FTE means roughly one more person's real time, once ramped up. Utilisation = demand ÷ available. Show the arithmetic and round FTE to one decimal.
7. **Flag the risks.** Over 100%: the plan cannot be delivered as it stands. Above the threshold for 2 or more consecutive periods: sustained burnout and delivery risk. Above it for one period: a peak to manage. Clearly below it: room for new work, improvement or learning, never a performance issue. To test new work, add it as a scenario and show utilisation with and without it.
8. **Find the pressure points.** Bottleneck roles (highest utilisation, work queuing behind them), single points of failure (work only one person or role can do, so one absence stops it), peaks and what drives them, dependencies on other teams, and the weakest data. If the conclusion flips when a rough estimate moves by about 20%, say so.
9. **Give options to rebalance**, with trade-offs in time to take effect, cost and risk, never invented figures:
   - **Reprioritise or stop:** defer, cut or re-scope work; name what would move and who must agree.
   - **Redistribute:** move work to roles or teams with room, cross-train or pair; this also reduces single points of failure.
   - **Automate or simplify:** remove recurring work with self-service, templates, tooling, or fewer and shorter meetings.
   - **Contractor or agency:** for time-bound peaks or specialist work; needs briefing, usually costs more per hour, and the knowledge leaves with them.
   - **Hire:** for a shortfall that is sustained and structural; size the role and timing in `headcount-plan`, then request it with `req-builder`.
   Planned overtime is not an option to rely on. Suggest a combination with a one-line reason; the manager decides.
10. **Check and offer next steps.** Run the bias check in Good practice, list every assumption and placeholder, and offer a scenario with different assumptions, a hiring plan (`headcount-plan`), the cost of contractor versus hire (`budget-note`) or a skills check (`skills-gap`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Capacity check: [Team or roles], [period]

**Purpose:** [new work / priorities / hiring case / health check] · **Level:** [team / role / individual on request] · **Periods:** [weeks / months / quarters] · **Threshold:** [85%] · **Sources:** [roadmap, ticket data, team list]

**Summary:** [2–3 lines: overall gap, where and when it bites, suggested direction]

### Assumptions
| Assumption | Value | Source |
|---|---|---|
| Full-time week | [h] | [user] |
| Overhead / ramp-up / contingency | [values] | [user / default, editable] |
| Holidays and leave | [days per role and period] | [user / to confirm] |

### Demand (hours)
| Role or team | Work | Type | [Period 1] | [Period 2] | [Period 3] | Source |
|---|---|---|---|---|---|---|
| [Role] | [project / support / on-call / meetings] | [project / recurring] | [h] | [h] | [h] | [user estimate / ticket data / assumed] |

### Supply (hours)
| Role or team | Period | FTE | Contracted | − Holidays and leave | − Overhead | Ramp-up and leavers | Available |
|---|---|---|---|---|---|---|---|
| [Role] | [Period] | [FTE] | [h] | [h] | [h] | [h] | [h] |

### Capacity table
| Role or team | Period | Demand (h) | Available (h) | Gap (h) | Gap (FTE) | Utilisation | Flag |
|---|---|---|---|---|---|---|---|
| [Role] | [Period] | [h] | [h] | [+/− h] | [+/− FTE] | [%] | [over 100% / sustained over threshold / peak / room] |
| **Total** | [Period] | [h] | [h] | [+/− h] | [+/− FTE] | [%] | |

Negative gap = shortfall, positive = slack. 1 FTE = [net hours one full-time person has in the period].

### Pressure points
- **Bottlenecks:** [role, period, why]
- **Single points of failure:** [work only one person or role can do]
- **Peaks:** [periods over the threshold and what drives them]
- **Weakest data:** [estimates to confirm first]

### Options to rebalance
| Option | What it means here | Effect on gap | Trade-offs |
|---|---|---|---|
| Reprioritise or stop | [work to defer, cut or re-scope] | [h or FTE, or "to estimate"] | [time, cost, risk] |
| Redistribute | [...] | [...] | [...] |
| Automate or simplify | [...] | [...] | [...] |
| Contractor or agency | [...] | [...] | [...] |
| Hire | [role, from when] → `headcount-plan` | [...] | [...] |

**Suggested:** [combination]: [one-line reason]. The manager decides.
**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder and assumption left, or "none"]
```

Keep the capacity table and pressure points self-contained so they can be pasted straight into `headcount-plan` or `skills-gap`.

## Good practice

- **Planning, not performance:** this compares workload with time, not output between people. Never use it to monitor, score or rank individuals; if asked to, explain that it is unreliable, damages trust and may be regulated, and offer the team or role view. Individual rows only when the user gives per-person workload and asks; share them only with that person and their manager, and label them as workload.
- **Inclusive language and bias check:** part-time staff, people on leave and people with adjustments or flexible patterns have the availability in their agreement: plan around it and never call them "low capacity" or a problem. Don't assume someone can absorb more because they are junior, new, without caring responsibilities or "always cope". Count invisible work as demand (onboarding others, coordination, interviewing, being the go-to person) and check who carries it. Share on-call and out-of-hours work fairly.
- **Privacy:** collect only roles, contracted hours or FTE and availability dates; use role labels or initials; leave out health, family or other reasons behind leave or reduced hours.
- **Honest numbers:** show every assumption and the arithmetic, label each source, never present a default as an industry benchmark, and plan on contracted hours, never on overtime or unpaid extra time. Some slack is healthy: close to 100% leaves no room for sickness, urgent work or improvement.

## Limits and escalation

- Whenever the result may change hours, rotas or headcount, add one line: "Working-time limits, overtime, on-call and rest rules, and the rules on monitoring employees' work, depend on country, contract and any collective agreement; check them before acting on this." Give no legal conclusions.
- This is a planning estimate, not evidence about anyone's performance and not, on its own, a basis for decisions about anyone's employment.
- Recommend an employment lawyer or qualified HR specialist when:
  - the analysis shows persistent excessive hours or overtime, or the plan depends on them;
  - someone plans to reduce headcount, cut hours or change contracts, roles or shift patterns on the basis of the analysis;
  - workload data would come from time-tracking, activity-monitoring or productivity tools applied to individuals;
  - a works council, union or employee representatives may have rights over workload, working time, monitoring tools or restructuring;
  - contractors or agency workers would do core, long-term work (employment status depends on country);
  - someone raises stress, burnout or health concerns linked to workload: also involve occupational health where available.
