---
name: board-summary
description: Writes the people section of a board or investor update from an HR dashboard, headcount plan, budget note or reporting outputs, and returns a one-page narrative with 3 to 5 key metrics, progress against the plan, main risks and mitigations, and the decisions or support asked of the board, in plain language and at an aggregated level. Use when the user asks to report on people to the board or investors, including the team section of an investor letter or update, or says things like "write the people update for our board deck", "summarise HR for the investor update", "what should we tell the board about hiring and attrition" or "draft the people slide for the quarterly board meeting". Not for the recurring internal dashboard (hr-dashboard) or communicating to employees (company-update).
metadata:
  department: people-reporting
---

# Board summary

Write the people section of a board or investor update: one honest page that shows how the team is doing against plan, what the main risks are and what the company needs from the board, at an aggregated level.

## When to use

- Writing the people section of a quarterly board pack, a monthly investor update or an annual review.
- Turning an `hr-dashboard` update, a `headcount-plan`, a `budget-note` or the headlines of `hiring-report`, `attrition-review` or `pulse-analysis` into a short narrative for the board.
- Preparing one people slide with speaker notes for a board meeting.
- Editing a draft people section for clarity, honesty and confidentiality.

Not for: the recurring internal metrics view (use `hr-dashboard`, which feeds this skill), a deep dive on one topic (`hiring-report`, `attrition-review` or `pulse-analysis`), communicating to employees (`company-update` in the employee-comms plugin), announcing a restructuring or other organisational change (`change-message`), or planning and costing hires (`headcount-plan` or `budget-note` in the workforce-planning plugin).

## Inputs

Accept whatever the user has: an `hr-dashboard` update, a `headcount-plan` or `budget-note` (workforce-planning plugin), the headline lines from `hiring-report`, `attrition-review` or `pulse-analysis`, last period's board section, notes, or a file if the environment can read one. Extract everything you can before asking anything. Aggregated figures are enough: no names or individual records are needed.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The period and the readers: board meeting or investor update, who receives it (directors, investors, observers) and whether it may be shared further (for example in a data room).
2. This period's people figures with their definitions, at least end headcount, hires and leavers, ideally as an `hr-dashboard` update.
3. The plan to report against: planned hires or headcount for the period (`headcount-plan`) and, if people cost is reported, the budget (`budget-note`).
4. The main risks the user sees and what, if anything, they want to ask of the board (a decision, input, introductions), or "none".

**Optional.** Use if given; otherwise leave a visible placeholder like `[figure]`. Never invent figures, reasons, risks, mitigations, owners or asks.

- Previous period's board section or figures, calculated the same way.
- Key hires made or open, by role, and which senior appointments are already announced.
- Engagement headline (eNPS, participation) from `pulse-analysis`; people cost against budget, totals only.
- Format: one page (default) or one slide plus speaker notes; the company's board-pack headings or length limit.
- The minimum group size, if not 5; diversity figures, only already aggregated and only if wanted in the board pack.
- Context that changes the legal picture: listed or about to list, a fundraise or transaction under way, countries where people work.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather and screen.** Read the inputs, note what is known, ask only for missing required items. Take figures and definitions from `hr-dashboard` word for word, planned headcount from `headcount-plan` and budgeted people cost from `budget-note`. In the same message (at most 4 questions in total; group flags into one question), screen for:
   - **Individual matters:** one person's performance, pay, health, leave or discipline. Leave them out and say so.
   - **Legally sensitive items:** ongoing disputes or claims, investigations, whistleblowing reports, restructuring or redundancies not yet consulted on, executive pay or severance. List each and ask: include as given, generalise, move to a separate confidential paper, or leave out.
   - **Market-sensitive information**, if the company is listed, about to list or in a transaction.
2. **Check the boundary.** Raw exports or individual records → work from totals only, repeat no one's data, and offer `hr-dashboard` to set the figures and definitions first. A message for employees → `company-update`. A planned restructuring to announce → `change-message`, after legal advice.
3. **Write the headline:** one honest sentence on the people story of the period, good or bad, and what is being done about it. No headline the figures don't support.
4. **Pick 3–5 key metrics** that tell that story, usually from: headcount against plan, hires and leavers, voluntary (or regretted) attrition, critical roles open and time to fill, engagement, people cost against budget. Use the `hr-dashboard` definitions and state each in the Definitions table. Show plan and previous period only when given; put counts next to percentages, changes in rates as percentage points, and label annualised rates.
5. **Report progress against the plan:** hires made against planned, by function where groups meet the threshold; critical roles open and their status; key hires by role, with a name only for a senior leader whose appointment is already announced and whom the user names. Reconcile start + hires − leavers with end headcount and flag any gap. Give the reasons for slips only as the user states them, otherwise `[reason to confirm]`.
6. **Protect small groups.** Apply the minimum group size (default 5, editable) to every figure: functions, cohorts, leavers by reason, survey groups. Combine or omit small groups and say so, and avoid figures that let readers work out a small group by subtraction (a total next to all but one of its parts). In small companies keep most figures company-wide. Keep commentary free of details that point to one person. This covers every line of the output, including checks, reconciliations, notes and explanations: once a group is combined or left out, never show its own figure, or the separate figure of a group it was combined with, anywhere else.
7. **Set out the risks:** 2–4 the user raises or confirms, for example key-person dependency, hiring delays on critical roles, attrition in a critical team, engagement signals or a compliance gap. For each: the effect on the business plan, the mitigation and an owner by role, as given; otherwise `[mitigation]` and `[owner]`. Describe key-person risk by capability, never by anyone's personal circumstances. If the data shows a pattern the user did not mention, raise it as a question, not as a risk in the draft.
8. **Write the asks:** only what the user wants from the board, each with what is asked, why and by when. If there is none, write "No decisions requested this period."
9. **Draft** in plain language: concise, factual, no spin; misses and bad news stated plainly with what is being done; HR terms explained on first use. Keep it to one page, with definitions at the end. For a slide, keep the headline, metrics, top risks and asks on the slide and the detail in short speaker notes.
10. **Check and offer next steps.** Run the checks in Good practice, list every placeholder, suppressed figure and held-back item, and remind the user to remove the review notes before sending. Offer the slide version, an updated `hr-dashboard`, or a deep dive where a board question needs one.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## People: [Company], [period]
**For:** [board / investors] · **Sources:** [hr-dashboard, headcount-plan, budget-note, other] · **Data as of:** [date] · **Minimum group size:** [5] · **Status:** draft for [CEO / founder] review

**Headline:** [One honest sentence: the people story this period and what we're doing about it.]

### Key metrics
| Metric | This period | Plan or target | Previous period | Note |
|---|---|---|---|---|
| [Headcount, end of period] | [n] | [n] | [n] | [one line] |
| [Voluntary attrition, annualised] | [x.x]% ([n] leavers) | [target] | [x.x]% | [± x.x pp; one line] |

### Progress against the hiring plan
- **Hires:** [n] of [n] planned this period; [ahead / on track / behind] for the year
- **Key hires:** [role] joined in [month]; [role] open since [month], [status]
- **Slips:** [role or function]: [reason as given] → [what we're doing]

### Risks and mitigations
| Risk | Effect on the plan | Mitigation | Owner | Trend |
|---|---|---|---|---|
| [e.g. key-person dependency in [capability]] | [effect] | [mitigation] | [role] | [new / unchanged / improving / worsening] |

### Decisions or support requested
1. **[Decision / input / introduction]:** [what and why], by [date]
[or "No decisions requested this period."]

### Definitions
| Metric | Definition | Source |
|---|---|---|
| [Metric] | [definition as in hr-dashboard] | [system or skill] |

---
**Review notes (remove before sending):** Not shown (below [5]): [groups combined or left out] · Held back for separate discussion: [flagged items and what was decided, or "none"] · Placeholders to fill: [list, or "none"]
```

Slide version, on request:

```markdown
### People, [period]
**[Headline]**
- [3–5 metrics, one line each, with plan or previous period]
- **Top risks:** [risk → mitigation], [risk → mitigation]
- **Ask:** [ask, or "None this period"]

**Speaker notes:** [3–5 sentences: the story, what changed against plan, the main risk and its mitigation, the ask.]
```

## Good practice

- **Only the user's numbers:** every figure traces to the inputs or a definition. No external benchmarks, "typical" rates or market data from memory; if the board wants a comparison, the user supplies a source and it is cited.
- **Consistency:** same definitions as `hr-dashboard` and earlier board packs; a changed definition is stated, never hidden. With small numbers, say how much one person moves a rate and call swings patterns to watch, not trends.
- **No spin:** no "record", "world-class" or "best ever" unless the data shows it; misses come early and plainly; plans not yet approved are never presented as done.
- **Confidentiality:** aggregates only; never individual performance, pay, health, leave or disciplinary matters. Assume the pack may be forwarded to investors or a data room.
- **Sensitive data:** diversity or other special-category figures only when the user provides them already aggregated and wants them in the board pack; apply the threshold and add a one-line legal flag. Never ask for individual sensitive data.
- **Bias and inclusive language:** neutral, blame-free wording and gender-neutral role titles; describe differences between groups as patterns to look into, never explain them by the group's characteristics; never rank teams, managers or people.
- **Privacy:** roles instead of names except announced senior appointments; suggest removing names and IDs from anything pasted in.

## Limits and escalation

- When employee data goes to external directors or investors, the company is listed, or restructuring is mentioned, add one line: "Rules on sharing employee data with boards and investors, on disclosure by listed companies and on consulting staff before restructuring vary by country: check them for [country/region]." Give no legal conclusions.
- The summary describes groups. It must not be used for decisions about individuals; if that is the aim, stop and recommend an employment lawyer.
- Recommend an employment lawyer, company counsel or a data-protection specialist, as relevant, before including:
  - anything that could be market-sensitive, if the company is listed, about to list or in a fundraise or transaction;
  - litigation, employment claims, investigations or whistleblowing reports, which counsel usually reports separately;
  - restructuring, redundancies or major changes to terms not yet consulted on, which may carry duties to inform or consult employees first;
  - executive pay, severance or executive equity, which usually go to a remuneration committee with specialist advice;
  - personal or sensitive data beyond aggregates, or a pattern that points to a possible discrimination issue.
