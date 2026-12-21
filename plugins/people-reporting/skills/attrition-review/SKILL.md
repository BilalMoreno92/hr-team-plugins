---
name: attrition-review
description: Analyses employee departures from leaver data, exit interview themes or HR exports, and returns attrition and retention rates with clear definitions, voluntary versus involuntary and regretted turnover, patterns by team, tenure and reason above a minimum group size, themes from exit feedback and actions to improve retention. Use when the user asks to understand why people leave, measure turnover or plan retention, or says things like "why are people leaving", "calculate our attrition rate for the year", "summarise our exit interviews" or "which teams have the highest turnover". Not for the recurring HR dashboard (hr-dashboard) or a narrative for the board (board-summary).
metadata:
  department: people-reporting
---

# Attrition review

Show how many people left, how fast and why, with stated definitions and the arithmetic behind every rate, so leaders can act on retention without exposing or guessing about individual leavers.

## When to use

- Measuring attrition, turnover or retention for a year, quarter or other period, with clear definitions.
- Understanding why people leave: patterns by team, tenure, role level, location and reason.
- Summarising exit interview notes or leaver survey answers into themes.
- Checking early attrition (first 90 days, first year) as a signal about hiring and onboarding.
- Turning the findings into retention actions and preparing figures for the dashboard or board.

Not for: the recurring one-page metrics view (use `hr-dashboard`, which can take this review as input), the narrative for a board or investors (`board-summary`), engagement or pulse survey results (`pulse-analysis`), backfilling a role (`req-builder` in the workforce-planning plugin) or handling one person's exit or dispute.

## Inputs

Accept whatever the user has: a leaver list or HRIS export, headcount reports, exit interview notes or exit survey summaries, or files if the environment can read them. Extract everything you can before asking anything. Leaver lists need no names: suggest removing them and keeping leave date, team, role level, location, start date or tenure, voluntary or involuntary, reason category and the regretted flag if one is used.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Period and purpose: the period to review (for example a calendar year or a quarter) and what the review is for (understanding, a retention plan, the dashboard, the board).
2. Headcount: employees at the start and end of the period, or monthly headcount, and who counts (employees only, or also fixed-term staff, interns or contractors).
3. Leavers in the period: the number, ideally as the anonymised list above, with at least voluntary or involuntary for each.
4. Exit feedback, if any: exit interview notes, exit survey results or themes already drawn from them, and how many leavers they cover.

**Optional.** Use if given; otherwise leave a visible placeholder like `[previous period]`. Never invent figures, reasons, classifications, benchmarks or dates.

- Minimum group size for reporting (default 5).
- Headcount by team, location or level, to turn group counts into rates; hires in the period, for early attrition.
- The company's own definitions: reason categories, tenure bands, what "regretted" means and who decides it.
- Previous periods calculated the same way, for comparison.
- Diversity or other sensitive data, only already aggregated by group (headcount and leavers per group), never individual records.
- Context in the period, as given (reorganisation, layoffs, acquisition, office move, policy change); country, and whether there is a works council or union.

If the user only wants a quick draft, skip the questions, use placeholders and say the result is provisional.

**Definitions** (state the ones used in every output; use the company's own if it has them):

| Metric | Calculation | Note |
|---|---|---|
| Average headcount | (headcount at start + headcount at end) ÷ 2, or the average of monthly headcounts if given | Say which |
| Attrition rate | leavers in period ÷ average headcount × 100 | For the period, not per year |
| Annualised rate | period rate × 12 ÷ months in period | Only when labelled "annualised"; unreliable for short periods |
| Voluntary / involuntary rate | voluntary (or involuntary) leavers ÷ average headcount × 100 | Say where retirements and ends of fixed-term contracts go |
| Regretted rate | regretted leavers ÷ average headcount × 100, and as % of leavers | Only if the company classifies it |
| Early attrition | leavers within 90 days and within 1 year: count and % of leavers; as a rate, hires in [cohort] who left within 90 days ÷ hires in [cohort] × 100 | Signal for hiring and onboarding |
| Retention rate | employees at start still employed at end ÷ employees at start × 100 | Ignores hires in the period; not 100 − attrition |

## Steps

1. **Gather.** Map the inputs to the definitions and ask only for missing required items. If a list contains names, contact details, free-text notes about individuals or sensitive personal data, suggest removing them and don't use them.
2. **Check the data.** Count each leaver once, by last working day in the period; internal transfers are not leavers. Check that start headcount + hires − leavers ≈ end headcount; if not, show the gap and ask rather than adjusting. Leavers with no recorded type or reason stay "not recorded", never guessed.
3. **Calculate the headline metrics** with the definitions, showing the arithmetic as `[leavers] ÷ [average headcount] × 100 = [rate]%`, rounded to one decimal. Report voluntary and involuntary separately, and regretted only with the company's own classification, never assigned by you. Annualise only when asked or needed for a comparison, and label it.
4. **Apply the minimum group size** (default 5, or the user's number) to every cut: team, tenure band, role level, location, reason category and any aggregated demographic group. Show a rate only for groups with at least that many people, and reasons, type or regretted status within a group only if it has at least that many leavers. Otherwise combine it with a similar group or leave it out, and say so. Leave out any figure that lets readers work out a small group by subtraction (for example the total and every team but one). This covers every line of the output, including checks, reconciliations, notes and explanations: once a group is combined or left out, never show its own figure, or the separate figure of a group it was combined with, anywhere else.
5. **Find the patterns.** Compare each group with the overall rate, with counts next to every percentage. Tenure bands show where in the employee lifecycle people leave (default: under 90 days, 3–12 months, 1–2 years, 2–5 years, 5+ years; or the company's own). With small numbers, say how much one leaver moves the rate (1 ÷ average headcount × 100 points) and call differences patterns to watch, not trends. Compare with previous periods only if given. No external benchmarks from memory: if asked "is this high?", offer a comparison with the company's own history or a benchmark the user provides with its source.
6. **Summarise exit feedback.** Paraphrased themes only, no verbatim quotes, and remove anything identifying (names, role, small team, tenure, specific incidents, distinctive phrasing). Weigh each theme by how often it came up ("[n] of [N] exit interviews") and note the limits: not every leaver is interviewed, and people are often guarded on the way out. Keep disclosures (harassment, discrimination, safety, threats) out of the review and flag them only in the notes, without detail (see Limits).
7. **Stay on the data.** Never name a leaver, speculate about why a particular person left or infer reasons that were not given. Say what the data shows and what it can't show.
8. **Propose retention actions** tied to a theme or pattern, each with an owner `[role]`, a date `[by when]` and the metric to watch next period. Point to the skill that helps: early attrition or onboarding themes → onboarding plugin (`90-day-plan`, `manager-checklist`, `buddy-guide`); role mismatch at hire → `role-brief` (recruiting plugin); growth and career → `learning-path` (learning-performance plugin); workload → `capacity-check` (workforce-planning plugin); pay or benefits → an action for the owner, with no figures invented. Leadership decides.
9. **Check and offer next steps.** Run the bias check in Good practice, list every placeholder and data issue, suggest charts in words, offer the tables as CSV blocks if the environment allows, and offer the headline lines for `hr-dashboard` or `board-summary`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Attrition review: [company or scope], [period]

**Purpose:** [understanding / retention plan / dashboard / board] · **Population:** [employees; fixed-term, interns, contractors in or out] · **Minimum group size:** [5] · **Sources:** [HRIS export, leaver list, exit notes]

**Summary:** [2–3 lines: headline rate, the main pattern, the main exit theme, suggested focus]

### Definitions used
| Metric | Definition |
|---|---|
| [Attrition rate] | [leavers ÷ average headcount × 100, for the period; average headcount = (start + end) ÷ 2] |

### Headline metrics
| Metric | Count | Rate | Arithmetic | Previous period (if given) |
|---|---|---|---|---|
| Attrition | [n] | [%] | [n] ÷ [avg headcount] × 100 | [%] |
| Voluntary / involuntary | [n] / [n] | [%] / [%] | [...] | [...] |
| Regretted (if classified) | [n] | [%] (and [%] of leavers) | [...] | [...] |
| Early leavers (90 days / 1 year) | [n] / [n] | [% of leavers or of hires] | [...] | [...] |
| Retention | [n] of [n at start] | [%] | [n] ÷ [n] × 100 | [...] |

One leaver more or fewer moves the attrition rate by [x] points.

### Patterns (groups of [5] or more only)
| Cut | Group | People | Leavers | Rate | Voluntary | Note |
|---|---|---|---|---|---|---|
| [Team / tenure band / level / location] | [Group] | [n] | [n] | [%] | [n] | [small numbers / combined with ...] |

### Reasons for leaving (as recorded)
| Reason category | Leavers | % of leavers | Voluntary / involuntary |
|---|---|---|---|
| [Category] | [n] | [%] | [n] / [n] |
| Not recorded | [n] | [%] | |

### Exit feedback themes ([n] of [N] leavers gave feedback)
1. **[Theme in plain words]:** [paraphrase] ([n] of [N] mentioned it)

### What this suggests
- [2–4 bullets: patterns stated as patterns, with their caveats]

### Actions to improve retention
| Theme or pattern | Action | Owner (role) | By when | Metric to watch | Related skill |
|---|---|---|---|---|---|
| [Theme] | [Action] | [role] | [by when] | [metric] | [skill] |

**Charts to consider:** [for example leavers by tenure band as a bar chart; attrition by quarter as a line, if previous periods are given]
**For the dashboard or board:** [3–5 headline lines with definitions, ready for `hr-dashboard` or `board-summary`]

---

**Notes for you (not for sharing)**
- **Groups combined or left out:** [list, or "none needed"]
- **Data issues:** [reconciliation gaps, missing types or reasons, or "none"]
- **Needs a different channel:** [disclosures or possible claims, without detail, or "none"]
- **Placeholders to fill:** [list every placeholder left, or "none"]
```

Leave out empty sections. If the user gives aggregated diversity data, add a "Patterns by [group]" table under the same threshold, with the one-line legal flag from Limits.

## Good practice

- **Inclusive language and bias check:** describe groups and leavers neutrally; never blame a team, manager or group on a rate alone, or explain attrition with stereotypes (age, parenthood, nationality, "job-hoppers"). Check whether involuntary exits or the regretted label fall unevenly on any group, using aggregated data only; regretted labels and manager-recorded reasons can carry bias and may differ from what leavers say.
- **Individuals stay out:** this is about patterns, never a judgement on any person who left or stayed, and never a list of "flight risks".
- **Privacy:** ask only for the fields above; suggest anonymising leaver lists before pasting; paraphrase exit notes; share group-level tables only with HR and leadership, and keep exit data only as long as company policy allows.
- **Honest numbers:** definitions and arithmetic in every output, counts next to percentages, labelled annualising, no benchmarks or trends not in the data, no claims of significance, and the same plain tone for good and bad results.

## Limits and escalation

- Add one line: "Rules on processing employee and leaver data, how long exit interview records may be kept and what leavers must be told depend on country; check them for [country/region] before storing or sharing this review." Give no legal conclusions.
- With diversity or other sensitive data, add one line: "Diversity data is sensitive and its use is regulated differently by country; use only aggregated figures above the minimum group size and check local rules first." Never ask for or analyse individual-level sensitive data.
- This review describes patterns; it is not evidence about any individual and not, on its own, a basis for decisions about anyone's employment.
- Recommend an employment lawyer or qualified HR specialist when:
  - patterns or exit feedback suggest discrimination, harassment, bullying or a hostile team or manager;
  - involuntary exits, or early or regretted exits, concentrate in a protected group according to aggregated data;
  - involuntary exits in a short period, or planned exits, may reach collective dismissal or redundancy consultation thresholds (these depend on country, numbers and timing);
  - a leaver has raised or threatened a legal claim (unfair or constructive dismissal, discrimination, whistleblowing): keep their case out of the review;
  - exit feedback discloses harassment, discrimination, a safety risk or wrongdoing: handle it through the proper channel (HR, the designated contact or speak-up process), not in this report;
  - a works council, union or employee representatives may have rights over the data or the planned actions.
