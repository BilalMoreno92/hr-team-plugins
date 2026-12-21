---
name: budget-note
description: Turns a headcount plan or a list of hires into a people-cost budget note, using the salaries and employer on-cost rates the user provides, and returns monthly or quarterly cost by role and team, the in-year and full-year impact, base and alternative scenarios, assumptions and risks, written for founders or finance. Use when the user asks to cost hires, budget headcount or show the payroll impact of a plan, or says things like "how much will these hires cost this year", "build a headcount budget for the board", "what's the full-year cost of the hiring plan" or "compare the cost of hiring now versus in Q3". Not for choosing which roles to hire (headcount-plan) or the approval request for one role (req-builder).
metadata:
  department: workforce-planning
---

# Budget note

Turn a hiring plan into a people-cost note that founders or finance can check line by line: what the new hires cost this year, what they cost at full run rate, and what changes if timing or numbers move.

## When to use

- Costing a headcount plan or a list of hires for the budget, a board pack or a fundraising model.
- Showing the in-year cost of hires next to their full-year (annualised) cost.
- Comparing timing or size options: hiring now versus later, fewer hires, staggered start dates.
- Updating the cost after start dates, salaries or on-cost rates change.

Not for: choosing which roles to hire or when (use `headcount-plan`), the approval request for one role (`req-builder`), the board narrative (`board-summary` in the people-reporting plugin), or setting pay for a candidate (`offer-packet` in the offers-and-starts plugin).

## Inputs

Accept whatever the user has: the output of `headcount-plan`, a spreadsheet summary, a list of roles, or a file if the environment can read one. Extract everything you can before asking anything. Role labels are enough: no names are needed.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The roles: title or role label, team, number of hires and planned start month for each (a quarter is enough to start).
2. Annual base salary or band midpoint for each role, and the currency.
3. Employer on-cost rate or rates (payroll taxes, social security, pension, benefits) as a % of salary or a fixed amount per head, from finance or payroll; one set per country if hires are in more than one.
4. The budget period (for example the financial year), monthly or quarterly view, and who will read the note (founders, finance, board).

**Optional.** Use if given; otherwise leave a visible placeholder like `[recruiting fee]`. Never fill a gap with a typical rate, market salary or percentage.

- One-off costs per hire: recruiting or agency fee, equipment, relocation, signing bonus, and the month each is paid.
- Bonus target and expected payout, commission, or a cash cost of equity that finance has quantified.
- A pay review in the period (month and %), extra salary payments (for example a 13th month), allowances.
- FX rates and their date, if costs are in more than one currency.
- The current payroll baseline, budget lines already approved (for example backfills), and an alternative scenario the user wants.

If the user only wants a quick draft, skip the questions: build the tables with placeholders and formulas so finance can drop the numbers in.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From `headcount-plan`, take roles, teams, quarters and priorities word for word. If only a quarter is given, use its first month as the start month and label it as an assumption (it gives the higher cost).
2. **Check the boundary.** If the roles are not decided yet, say so and offer `headcount-plan`. If the user needs the case for one role, cost it here and point to `req-builder` for the request.
3. **Set the cost basis per role**, using only the user's figures:
   - Monthly base = annual base salary ÷ 12. Cost the annual total even if it is paid in more than 12 instalments, unless finance wants cash timing.
   - Monthly on-cost = monthly base × on-cost % (+ fixed per-head amounts ÷ 12). Apply caps, thresholds or tiers only if the user gives them; otherwise note that the flat rate given was used.
   - Monthly bonus accrual = annual base × bonus target × expected payout ÷ 12, or the whole amount in the payout month if finance prefers; say which.
   - Monthly fully loaded cost = monthly base + monthly on-cost + bonus accrual.
   - Full-year (annualised) cost = monthly fully loaded cost × 12, without one-off costs.
   - Missing figure: keep the placeholder (`[salary]`, `[on-cost %]`) in the formula and the table, and carry it into the totals as a term (for example "+ [salary] ÷ 12 × (1 + [on-cost %]) × 9 months") rather than a number.
4. **Cost the period.** Months in period = from the start month to the end of the period, inclusive; count the start month in full unless the user wants proration (say which). In-year cost = monthly fully loaded cost × months in period × number of hires, plus one-off costs in the month they fall (the start month by default). Apply a pay review from its month only if given. A quarter is the sum of its months.
5. **Convert currencies only as given.** Use the user's FX rate and its date; without one, show totals per currency and a `[FX rate]` placeholder.
6. **Build the tables.** By role and team, by month or quarter, with team subtotals, a grand total and the number of new hires in seat at each period end. If a baseline is given, add it as one line so total payroll shows; otherwise say the note covers new hires only.
7. **Run the scenarios.** Base plus one alternative: the user's, or by default every hire starting one quarter later. Show the change against base for in-year cost and run rate. Add more scenarios only if asked.
8. **Add a sensitivity line or two**, for example: one quarter's slip on the largest role; salaries [5]% above plan; on-cost one point higher. Label the steps as illustrative and editable.
9. **Round consistently.** Calculate with unrounded figures; show money to the nearest [100 or 1,000] and percentages to one decimal; note that totals may not add because of rounding.
10. **Check** pay equity and privacy (see Good practice), then list assumptions, risks, decisions needed and every placeholder left.
11. **Offer next steps:** the cost line for each role for `req-builder`, the headline numbers for `board-summary` (people-reporting plugin), or another scenario.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## People-cost budget note: [period]
**For:** [founders / finance / board] · **Currency:** [currency] · **Basis:** [headcount plan / list of roles], [date] · **Status:** draft for finance review

### Headline
- **New hires:** [n] across [teams], starting [first month] to [last month]
- **In-year cost ([period]):** [amount] base · [amount] [alternative]
- **Full-year run rate once all hires are in:** [amount] a year
- **One-off costs:** [amount] ([recruiting, equipment, relocation])
- **Biggest swing:** [e.g. a one-quarter slip on all hires changes in-year cost by [amount]]

### Cost basis by role
| Role | Team | Hires | Start | Annual base | On-cost | Monthly fully loaded | Full-year cost | One-off per hire |
|---|---|---|---|---|---|---|---|---|
| [Role] | [Team] | [n] | [month] | [salary or band midpoint] | [on-cost %] | [amount] | [amount] | [amount] |

### Base scenario by [month / quarter]
| Team: role | [Q1] | [Q2] | [Q3] | [Q4] | In-year total |
|---|---|---|---|---|---|
| [Team]: [Role] | [amount] | [amount] | [amount] | [amount] | [amount] |
| **[Team] subtotal** | | | | | |
| **Total** | | | | | |
| New hires in seat at period end | [n] | [n] | [n] | [n] | |

### Scenarios
| Scenario | What changes | In-year cost | vs base | Full-year run rate |
|---|---|---|---|---|
| Base | As planned | [amount] | — | [amount] |
| [Alternative] | [e.g. every hire starts one quarter later] | [amount] | [± amount] | [amount] |

**Sensitivity:** [one or two lines, each with its amount]

### How the numbers are built
- Monthly fully loaded = annual base ÷ 12 × (1 + on-cost %) + fixed benefits ÷ 12 + bonus accrual
- In-year cost = monthly fully loaded × months in period × hires + one-off costs in the period
- Full-year cost = monthly fully loaded × 12 (no one-off costs)
- Example, [Role]: [salary] ÷ 12 × (1 + [on-cost %]) = [monthly] × [n] months = [in-year]

### Assumptions
| # | Assumption | Value | Source |
|---|---|---|---|
| 1 | [e.g. start month when only a quarter was given] | [first month of quarter] | Assumption |
| 2 | [e.g. employer on-cost] | [%] | [finance / user] |

### Risks
- **Hiring delays:** [effect on in-year cost and on the work]
- **Salary drift:** [offers above midpoint, counter-offers]
- **On-cost changes:** [rate or benefit changes in the period]
- **Currency:** [exposure, or "none"]

### Pay equity check
[Same-level roles with different planned pay, for review; or "No differences between same-level roles in the data given"]

### Decisions needed
1. [e.g. approve the base scenario, or choose the start timing for [role]]

**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Only the user's numbers:** never use typical country on-cost rates, market salaries, agency fee percentages or benchmarks from memory. If asked what is typical, say the figure must come from finance, payroll, an accountant or a salary survey the user has, and use it with its source once given.
- **Show the working:** every figure traces to an input or a formula; label each assumption and its source; give one worked example per role.
- **Pay equity:** if roles at the same level or band have different planned pay in the data given, flag it for review with the figures, without guessing a reason. Budget the role, not a person: don't base planned pay on a candidate's previous salary or personal characteristics. Use gender-neutral role titles.
- **Privacy:** never list named individuals' pay. For backfills, use the approved budget line, not the leaver's salary. When the note will be shared widely (all-hands, board pack), show bands or team totals instead of role-level pay, and say who should see the detailed version.
- **Honest framing:** this is a planning estimate, not a payroll calculation; finance owns the final numbers.

## Limits and escalation

- Add one line: "Employer costs, payroll taxes, social security and benefits depend on country (and sometimes region or salary level): confirm the rates with finance, payroll or an accountant." Give no legal or tax conclusions.
- Out of scope: accounting treatment (accruals, capitalised salaries, tax credits), payroll tax calculation and cash-flow forecasting beyond the people costs given; refer to finance or an accountant.
- Recommend an accountant, payroll provider or employment lawyer, as relevant, when:
  - hires sit in more than one country, in a country without an entity, or with an employer of record (see the international-hiring plugin);
  - the note compares contractor and employee costs: classification depends on the actual working relationship, so never conclude that a role can be filled by a contractor;
  - bonus, commission or equity plans are being designed, or their tax and cost need assessing;
  - pay ranges in the note will be published or shared under pay transparency rules;
  - the budget leads to cutting existing roles or pay: restructuring and pay changes need legal advice before any plan or message.
