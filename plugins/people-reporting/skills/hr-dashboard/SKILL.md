---
name: hr-dashboard
description: Builds a recurring HR dashboard for HR and leaders from headcount, hiring, attrition and survey data or the outputs of the other reporting skills, and returns a one-page set of key people metrics with definitions, trends against previous periods and targets, red-amber-green status, short commentary and suggested charts, protecting small groups. Use when the user asks for an HR dashboard, people metrics or a monthly or quarterly HR report, or says things like "build a monthly people dashboard", "which HR metrics should we track", "update our headcount and turnover KPIs" or "give leadership a one-page view of our people data". Not for a narrative for the board or investors (board-summary) or a deep dive on one topic (hiring-report, attrition-review or pulse-analysis).
metadata:
  department: people-reporting
---

# HR dashboard

Design or update a one-page dashboard of key people metrics that HR, founders and leaders can read in five minutes, with the same definitions every period so the trends mean something.

## When to use

- Designing a people dashboard for the first time: which 8–12 metrics to track, how each is defined, where the data comes from, who owns it and how often it is updated.
- Filling in the monthly or quarterly dashboard from headcount, hiring, attrition, survey and cost data.
- Pulling the outputs of `hiring-report`, `attrition-review` and `pulse-analysis` into one view for the leadership team.
- Revising the metric set after the company grows, goals change or a definition needs fixing.

Not for: the people section of a board or investor update (use `board-summary`), a deep dive on one topic (`hiring-report`, `attrition-review` or `pulse-analysis`), planning or costing hires (`headcount-plan` or `budget-note` in the workforce-planning plugin) or survey results written for employees (`survey-summary` in the employee-comms plugin).

## Inputs

Accept whatever the user has: last period's dashboard, the outputs of `hiring-report`, `attrition-review` or `pulse-analysis`, a `headcount-plan` or `budget-note` (workforce-planning plugin), an HRIS, ATS or payroll export summary, or a file if the environment can read one. Extract everything you can before asking anything. Aggregated figures are enough: no names or individual records are needed.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The mode: design a new dashboard, or update one for a period (which month or quarter).
2. Who reads it (HR, founders, leadership team, managers), the approximate headcount, and the people goals or questions it should answer this year.
3. To update: the metrics and definitions used so far (or "use the core menu") and this period's figures, at least start and end headcount, hires and leavers.
4. To design: where the data lives today (HRIS, ATS, payroll, survey tool, spreadsheets) and who could own each source.

**Optional.** Use if given; otherwise leave a visible placeholder like `[target]`. Never invent figures, targets, trends or reasons.

- Targets or thresholds per metric (what counts as green, amber and red), set by the user or the leadership team.
- Previous periods' figures calculated the same way, and the same period last year.
- Cuts wanted (team, location, level, tenure band) and the minimum group size, if not 5.
- Extra aggregated data: absence rate, promotions and internal moves, people cost against budget, diversity figures (see Good practice).
- Known reasons behind changes, actions under way and data issues, for the commentary.

If the user only wants a quick draft, skip the questions: use the core menu, fill what the data supports and leave placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From the reporting skills, take figures and definitions word for word; from `headcount-plan`, the planned headcount for the period; from `budget-note`, the budgeted people cost.
2. **Check the boundary.** A narrative for the board or investors → offer `board-summary` and give it this dashboard. A question that needs a deep dive (why people leave, where hiring stalls, what the survey says by team) → give the headline here and point to the matching skill. If individual records arrive (names, reasons, health details), work only with totals, repeat no one's data, and suggest sending aggregates next time.
3. **Choose the metrics** (design mode, or when no metric set exists). Pick 8–12 from the core menu, each tied to a stated goal or question; list any the company can't source reliably yet under "Later". An editable starting point: under ~50 people, headcount vs plan, hires and leavers, open roles, time to fill, attrition, early attrition, eNPS and people cost vs budget, company-wide only; 50–200, add voluntary vs involuntary attrition, internal moves, absence and team cuts that meet the threshold; 200–500, add promotion rate, internal fill rate and level or location cuts. For each metric record its definition, source, owner, frequency, target or `[target]`, and status rule.

   **Core menu.** Write the definitions into every dashboard; where a source skill or the company defines a metric differently, keep that definition and say so.

   | Metric | Definition | Source |
   |---|---|---|
   | Headcount and FTE | Employees on the first and last day of the period; FTE = contracted hours ÷ full-time hours, summed. State whether contractors, interns and people on leave count | HRIS |
   | Hires, leavers, net change | Start dates and last days in the period; net change = hires − leavers, compared with planned headcount | HRIS, `headcount-plan` |
   | Open roles, time to fill or hire | Approved roles open at period end; time to fill = median days from role opened to accepted offer; time to hire = median days from application to accepted offer | `hiring-report`, ATS |
   | Attrition (total, voluntary) | Leavers in the period ÷ average headcount ((start + end) ÷ 2) × 100, for the period; annualised = period rate × 12 ÷ months in period, only when labelled | `attrition-review` |
   | Early attrition | Hires in [cohort] who left within 90 days (and within 1 year) ÷ hires in [cohort] × 100 | `attrition-review` |
   | Engagement, eNPS, participation | Score as the survey defines it; eNPS = % promoters (9–10) − % detractors (0–6); participation = responses ÷ invited × 100 | `pulse-analysis` |
   | Absence rate | Days lost ÷ working days available × 100, only if given aggregated; never reasons or health details | HRIS, payroll |
   | Internal moves, promotions | Promotions and transfers in the period, as a count and % of average headcount; internal fill rate = roles filled internally ÷ roles filled × 100 | HRIS |
   | People cost vs budget | Actual people cost for the period against budget, as amount and % variance, totals only | Finance, `budget-note` |
   | Diversity (optional) | Only aggregated figures the user provides, as in Good practice | User |

4. **Calculate** (update mode) from the figures given only. Reconcile start + hires − leavers ± transfers with end headcount, and flag any gap as a data issue rather than forcing it. Keep definitions and population identical to the previous period; if one changes, say so on the dashboard and mark the trend break. Show rates to one decimal and changes in rates as percentage points, with counts next to percentages.
5. **Protect small groups.** Apply the minimum group size (default 5, editable) to the population behind every figure in every cut: team headcount, hires in a cohort, survey respondents. Combine small groups ("Other teams") or leave them out and say so, and hide one more figure when a total and the other groups would let readers work out a small group by subtraction. Keep commentary free of details that point to one person ("the only leaver in Finance"). This covers every line of the output, including checks, reconciliations, notes and explanations: once a group is combined or left out, never show its own figure, or the separate figure of a group it was combined with, anywhere else.
6. **Show trends only from data given:** against the previous period and the same period last year when provided; otherwise `[previous]`. No external benchmarks or "typical" rates from memory. With small numbers, say how much one person moves a rate and suggest a rolling 12-month view.
7. **Set status.** Red, amber or green only against a target or threshold the user sets, with the rule written in the definitions. Without one, show the trend and `[target]`, never a colour.
8. **Write the commentary:** 3–5 bullets, each "what changed, why (as known), what we're doing". Reasons come only from the user or the source skills; otherwise write `[reason to confirm]`. List data quality issues separately (missing months, changed definitions, low survey participation).
9. **Suggest charts in words**, at most four, for example "line: headcount by month against plan", "columns: hires and leavers by quarter", "line: rolling 12-month attrition", "bars: eNPS by survey wave". The minimum group size applies to charts too.
10. **Keep it to one page:** key metrics, headcount movement, commentary, definitions; detail goes to the deep-dive skills. Offer the key-metrics table as a CSV block if the environment allows; never depend on running code.
11. **Check and offer next steps.** Run the checks in Good practice and list every placeholder and suppressed figure. Offer `board-summary`, a deep dive, or to keep these definitions as the standard for next period.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Design mode:

```markdown
## HR dashboard design: [Company]
**For:** [audience] · **Goals it serves:** [goal 1; goal 2] · **Updated:** [monthly / quarterly] · **Minimum group size:** [5]

| # | Metric | Why we track it | Definition | Source | Owner | Frequency | Target | Status rule | Cuts |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [Metric] | [goal or question] | [definition] | [system] | [role] | [monthly] | [target] | [green / amber / red rule, or "trend only"] | [company / teams of 5+] |

**Later (not reliable yet):** [metric: what's missing] · **Placeholders to fill:** [list]
```

Update mode:

```markdown
## HR dashboard: [Company], [period]
**For:** [audience] · **Data as of:** [date] · **Sources:** [list] · **Minimum group size:** [5] · **Status:** draft for review

### Key metrics
| Metric | This period | Previous | Change | Same period last year | Target | Status |
|---|---|---|---|---|---|---|
| [Headcount, end] | [n] | [previous] | [± n] | [n] | [target] | [Green / Amber / Red / —] |
| [Voluntary attrition] | [x.x]% ([n] leavers) | [x.x]% | [± x.x pp] | [x.x]% | [target] | [—] |

### Headcount movement
| Start | Hires | Leavers | Transfers | End | Plan | vs plan |
|---|---|---|---|---|---|---|
| [n] | [n] | [n] | [± n] | [n] | [n] | [± n] |

### Commentary
- **[What changed]:** [why, as known, or [reason to confirm]] → [what we're doing, owner]

### Data quality
- [missing data, changed definition, trend break, or "none known"]

### Suggested charts
- [Line: headcount by month against plan]

### Definitions
| Metric | Definition | Source | Owner |
|---|---|---|---|
| [Metric] | [definition] | [system] | [role] |

**Not shown (below [5]):** [groups combined or left out] · **Placeholders to fill:** [list, or "none"]
```

## Good practice

- **Only the user's numbers:** every figure traces to the data given or a definition above. If asked what is "normal", say a benchmark needs a source the user has, and cite it once given.
- **Consistency:** same definitions, population and layout every period; a changed definition is stated on the dashboard, never hidden in the numbers.
- **Small groups:** the threshold applies to tables, charts, commentary and any CSV; when in doubt, combine.
- **Privacy:** aggregates only; no names, individual reasons for leaving, performance or health details. Suggest removing names and IDs from exports before pasting them.
- **Sensitive data:** use diversity or other special-category figures only when the user provides them already aggregated, apply the threshold and add a one-line legal flag. Never ask for individual sensitive data. Absence is a rate only: no reasons, diagnoses or named absences.
- **Bias and inclusive language:** describe differences between groups as patterns to look into, never explain them by the group's characteristics; keep commentary neutral and blame-free; never present team figures as a ranking of managers or people.
- **Honest framing:** a dashboard shows what changed, not why; keep causes as the user states them and call small-number swings patterns to watch, not trends.

## Limits and escalation

- Add one line: "Rules on processing employee data, especially absence, health and diversity data, vary by country: check what you may collect, report and share with your data-protection lead or a specialist." Give no legal conclusions.
- The dashboard describes groups. It must not be used for decisions about individuals (performance ratings, pay, selection for redundancy); if that is the aim, stop and recommend an employment lawyer.
- Recommend a data-protection specialist or employment lawyer, as relevant, when:
  - the user wants to collect, report or share health, diversity or other sensitive data;
  - the dashboard or its figures will be shared outside the company (investors, buyers, public or regulatory reports); use `board-summary` for the board narrative;
  - a pattern points to a possible discrimination or legal issue, such as leavers or absence concentrated in one group;
  - a report is legally required (for example pay gap or workforce reporting): out of scope here.
