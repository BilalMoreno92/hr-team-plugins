---
name: req-builder
description: Builds an approval request for one new or replacement headcount from a headcount plan, budget note or hiring manager's notes, and returns a one-page business case with the need, impact, alternatives considered, cost, timing, risks of not hiring and the approvers, ready for founders or finance to approve. Use when the user asks to justify, request or get approval for a new hire or backfill, or says things like "write a headcount request for a second designer", "justify this backfill to the CFO", "build the business case for a new role" or "I need approval to hire a data engineer". Not for defining the role and who to hire (role-brief) or costing the whole hiring plan (budget-note).
metadata:
  department: workforce-planning
---

# Req builder

Turn the case for one new or replacement role into a one-page approval request that founders or finance can approve, approve with conditions or defer in a single read.

## When to use

- Asking founders, the CEO or finance to approve one new role, whether or not it is already in the headcount plan.
- Justifying a backfill, including whether to replace the role like-for-like or reshape it.
- Turning a `headcount-plan` entry, a `budget-note` or a hiring manager's notes into a decision-ready request.

Not for: defining the role, requirements and who to hire (use `role-brief` in the recruiting plugin, once approved), costing the whole hiring plan (`budget-note`), building the year's plan (`headcount-plan`), measuring workload against people (`capacity-check`), or approving an offer to a chosen candidate (`approval-tracker` in the offers-and-starts plugin).

## Inputs

Accept whatever the user has: a `headcount-plan` entry, a `budget-note`, `org-mapper` output, the output of `capacity-check`, hiring manager notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The role: working title, team, level, and whether it is new or a backfill (for a backfill, the title of the role being replaced and whether the work has changed).
2. Why now: the problem or opportunity, and any evidence (a `capacity-check` gap, goals at risk, customer or revenue impact).
3. Alternatives already considered (redistributing work, contractor or agency, automating, internal move or promotion, delaying) and why each falls short, or "none yet".
4. Who approves (role titles are enough) and when the person should ideally start.

**Optional.** Use if given; otherwise leave a visible placeholder like `[salary band]`. Never invent salaries, on-cost rates, figures, dates or approvers.

- Salary band, fully loaded annual cost, in-year cost and one-off costs (from `budget-note`, finance or the user).
- Whether the role is in the approved plan or budget, and if not, what offsets it.
- Hiring manager (role), location and work model, contract type, country of employment.
- Expected time to hire, dependencies, reporting line and team size (`org-mapper`).
- The company's own approval template or thresholds, to follow instead of the default.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs and ask only for missing required items. From a `headcount-plan` role, take its team, level, new or backfill, priority, open and start quarters, rationale, dependencies, alternatives considered, risks and "internal first" flag; from `budget-note`, the band, fully loaded and in-year costs and their assumptions, word for word; from `org-mapper`, the reporting line and span; from `capacity-check`, the gap and its figures.
2. **Check scope.** One role per request. For several roles, offer one request each or point to `headcount-plan` and `budget-note`. If the user mainly wants requirements or a job description, point to `role-brief`.
3. **Frame a backfill.** Ask whether the work has changed since the role was last filled. Compare like-for-like with reshaping (different level, scope, hours, skills, merging or splitting work) and recommend one with a reason. Describe the role only: never the leaver's name, performance, reasons for leaving, health or personal circumstances.
4. **State the need.** In 2–3 sentences: the problem or opportunity and why now. List evidence only as given; mark unsupported claims `[evidence needed]` instead of inventing figures.
5. **Show the impact.** What the hire changes within 6–12 months, and the risk or cost of not hiring or of delaying (missed goals, sustained overtime, single points of failure, customer or revenue impact), qualitative unless figures were given.
6. **Weigh the alternatives.** Cover all five: redistribute, contractor or agency, automate or change the process, internal move or promotion, delay. For each, say whether it was considered and why it falls short or how it is used, for example a contractor as interim cover. Leave `[reason to confirm]` where no reason was given, and if an alternative looks viable, say so: approvers will ask.
7. **Cost it.** Use only figures from `budget-note`, finance or the user, and name the source of each. If an annual figure and a start date are given, in-year cost = fully loaded annual cost × months employed this financial year ÷ 12; show the arithmetic. Never assume on-cost rates or market pay; otherwise use placeholders. Flag if the band and level look inconsistent.
8. **Set timing and dependencies.** When to open the role, expected time to hire as given, target start, and what must be in place (budget release, manager time to interview and onboard, equipment, another hire first).
9. **Set the decision.** List approvers by role and the decision requested: approve, approve with conditions (for example a later start, a lower level or a review date) or defer, plus a decision date.
10. **Keep it to one page.** Prefer tables, cut repetition, run the bias and privacy checks in Good practice, and list open questions and every placeholder.
11. **Offer next steps.** Once approved, hand off to `role-brief` (recruiting plugin) with title, team, reason, level, budget and timing as written here. If deferred, note what would reopen the request and revisit it in `headcount-plan`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Headcount request: [Role title], [Team]

**Decision requested:** Approve / Approve with conditions / Defer · **Decision by:** [date] · **Prepared by:** [hiring manager role]

### Request summary
| Field | Detail |
|---|---|
| Title | [Role title] |
| Team | [Team] |
| Level | [Level] |
| Reason | [New role / Backfill of [role title]: like-for-like or reshaped, and what changes] |
| Reports to | [Hiring manager role] |
| Location / work model | [Location / work model] · [contract type] |
| Budget | [salary band] · fully loaded [annual cost] per year · [in approved plan / not in plan: offset by …] |
| Timing | Open by [date] · target start [start date] |

### The need
[2–3 sentences: problem or opportunity, and why now.]
- **Evidence:** [capacity-check gap, goal at risk, customer or revenue impact, as given]

### Impact
- **If we hire:** [what changes within 6–12 months]
- **If we don't, or delay by [n] months:** [risks and costs]

### Alternatives considered
| Option | Considered? | Why it falls short, or how it is used |
|---|---|---|
| Redistribute work in the team | [Yes / No] | [reason] |
| Contractor or agency | [Yes / No] | [reason] |
| Automate or change the process | [Yes / No] | [reason] |
| Internal move or promotion | [Yes / No] | [reason; internal candidates can apply on the same criteria] |
| Delay | [Yes / No] | [reason] |

### Cost
| Item | Amount | Source |
|---|---|---|
| Salary band | [salary band] | [budget-note / finance / hiring manager] |
| Fully loaded annual cost | [annual cost] | [source and assumptions] |
| In-year cost ([n] months from [start date]) | [in-year cost] | [arithmetic] |
| One-off costs (recruiting, equipment) | [amount] | [source] |

### Timing and dependencies
- **Open the role:** [date] · **Expected time to hire:** [weeks] · **Target start:** [start date]
- **Dependencies:** [what must be in place first, or "none"]

### Approval
| Approver (role) | Decision | Conditions | Date | Signature |
|---|---|---|---|---|
| [Approver role] | Approve / Approve with conditions / Defer | [conditions] | [date] | |

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

Keep the Request summary self-contained so it can be pasted straight into `role-brief`.

## Good practice

- **About the role, not a person:** describe the work, outcomes and level, never the ideal person. No wording about age, gender, background, family situation or nationality ("young", "fresh graduate", "digital native", "native speaker", "culture fit").
- **Fair selection:** an approved headcount does not pre-select anyone. If the hiring manager has someone in mind, inside or outside the company, note that the role will be filled on the same written criteria for every candidate, and that internal candidates are considered fairly. Set the level from the work, not from a target person's current title or pay.
- **Honesty:** separate evidence from opinion, keep the tone factual, and say plainly when the evidence is thin, a cheaper alternative looks viable or the timing is unrealistic.
- **Privacy:** use role titles, not names, for the leaver, team members and approvers. Never include an individual employee's pay; use bands or totals. Leave out anything about why someone left.

## Limits and escalation

- Employment costs, contract types and contractor rules depend on the country. Only when the role is based in another country, is fixed-term or temporary, or an alternative relies on contractors or agency workers, add one line: "Costs and contract rules depend on [country]; check them with finance and an employment lawyer before approving." Give no legal conclusions.
- Figures are drafts: ask finance or payroll to confirm the costs before the request is approved.
- Recommend an employment lawyer or qualified HR specialist when:
  - the new role changes or removes an existing employee's role, or the work moves away from someone still in post: stop before comparing the two roles, take advice first, and announce any change only after legal review (`change-message` in the employee-comms plugin);
  - the hire is cross-border or in a country where the company has no entity (use the international-hiring plugin, starting with `location-brief`);
  - a contractor is being converted to an employee, or employees' work is moving to contractors or an agency (worker status and transfer rules).
