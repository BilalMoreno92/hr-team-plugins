---
name: hiring-report
description: Turns pipeline data from an ATS export, spreadsheet or notes into a hiring report for HR and leaders, and returns funnel metrics by stage and role (applications, conversion, time to hire, time in stage, offer acceptance, source effectiveness), what changed since the last period, bottlenecks and recommendations, with metric definitions. Use when the user asks to report on recruiting, analyse the hiring funnel or explain why hiring is slow, or says things like "build our monthly hiring report", "where are candidates dropping out", "what's our time to hire this quarter" or "which sources bring the best candidates". Not for messages to individual candidates (candidate-updates) or the recurring HR dashboard (hr-dashboard).
metadata:
  department: people-reporting
---

# Hiring report

Turn pipeline data into an aggregate hiring report for HR and leaders: funnel metrics with clear definitions, what changed, where hiring gets stuck and what to do about it.

## When to use

- A monthly or quarterly recruiting report for HR, founders or the leadership team.
- Finding where candidates drop out, or why hiring is slow for a role or team.
- Comparing sources by hires and conversion, not just by volume.
- Checking hiring progress against the hiring plan, or preparing the hiring figures for `hr-dashboard`.

Not for: messages to individual candidates (use `candidate-updates` in the recruiting plugin), the recurring HR dashboard (`hr-dashboard`), the people section of a board update (`board-summary`) or channels and funnel targets for a new role (`sourcing-plan` in the recruiting plugin). Never for listing, scoring or comparing individual candidates: this report is aggregate only.

## Inputs

Accept whatever the user has: an ATS export or report, a spreadsheet, counts per stage, notes, the output of `headcount-plan` (workforce-planning plugin), or a file if the environment can read one. Extract everything you can before asking anything. Counts and dates are enough: suggest removing candidate names, contact details, CVs and interview notes before pasting; an ID per row is enough to calculate times.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Period, roles or teams covered, and the audience (HR, leadership, hiring managers).
2. The stages in order and how many people reached each one, per role, including offers made, accepted and declined.
3. Dates or durations for the time metrics: when each role opened, and application and offer-acceptance dates per hire (or the ATS's own time figures); stage entry dates if time in stage is wanted.
4. Where applicants and hires came from (counts per source), or "not tracked".

**Optional.** Use if given; otherwise leave a visible placeholder like `[not given]`. Never invent counts, rates, durations, trends, benchmarks, reasons or dates.

- The previous period's figures with the same definitions, for comparison.
- The hiring plan: roles to open and target start dates, for example from `headcount-plan`.
- The company's own metric definitions (these replace the defaults below) and minimum group size (default 5).
- Interviewer load (interviews per interviewer or panel) and feedback turnaround (days from interview to feedback).
- Offer decline and candidate withdrawal reasons, as recorded.
- Candidate experience signals: candidate survey results, response times or complaints.
- Funnel diversity data, only if already aggregated by stage (see Good practice); never collected per candidate.
- Country, if the report uses demographic data, covers automated or AI screening, or will be shared beyond HR and leadership.

If the user only wants a quick draft, skip the questions, report what the data supports and mark the rest `[not given]`.

**Default definitions** (editable: state the one used, and the company's own replaces it):

| Metric | Default definition |
|---|---|
| Applications | People who entered the pipeline for a role in the period (applied, sourced or referred), each counted once per role |
| Stage conversion | Moved to the next stage ÷ left this stage in the period (moved on, rejected or withdrew); people still in the stage are "in progress". With counts only: reached next ÷ reached this, noting those still in progress |
| Time to hire | Days from application (first contact for sourced candidates) to accepted offer; median per hire |
| Time to fill | Days from role opened (approved) to accepted offer; median per role filled |
| Time in stage | Days from entering a stage to leaving it; median |
| Offer acceptance rate | Accepted ÷ (accepted + declined) for offers decided in the period; pending offers listed apart |
| Source effectiveness | Per source: applicants, interviews reached, hires, applicant-to-hire conversion and share of hires |
| Open roles vs plan | Roles planned to open or start in the period versus opened, filled and late |
| Small number | A rate with fewer than 10 people behind it: shown, but flagged as too small to read into |

## Steps

1. **Gather.** Read the inputs, map them to the definitions and ask only for missing required items. Calculate from the data given and show the arithmetic for headline figures; reading files or running code is optional, never required.
2. **Check the boundary.** Messages to candidates belong in `candidate-updates` (recruiting plugin). Decline any request to rank, rate or comment on named candidates and offer the aggregate view instead.
3. **Fix the definitions.** Use the company's definitions where given, otherwise the defaults. Say whether times are time to hire or time to fill, and use medians with the count and range, since one long search distorts an average.
4. **Clean the data.** Put stages in one consistent order, count each person once per role, and list duplicates, missing dates and candidates with no status as data notes. Never fill gaps with estimates.
5. **Build the funnel**, per role and for all roles: people reaching each stage, conversion to the next and median time in stage. Always show counts next to percentages ("3 of 4, 75%") and flag small numbers.
6. **Times and offers.** Time to hire or fill per role and overall; offers made, accepted, declined and pending; decline and withdrawal reasons only as recorded, grouped and counted.
7. **Sources.** Hires and conversion per source, not just applicants. Name a best source only when the counts are large enough to compare; speak of quality of hire only from an aggregate measure the user gives.
8. **Plan and comparison.** Compare with the plan and the previous period only when that data is given and the definitions match; otherwise leave those columns out. No industry benchmarks from memory. With few hires, say that a change of one or two is not a trend.
9. **Find bottlenecks**, each backed by a figure: stages with long times or low conversion, interviews concentrated on a few interviewers, slow feedback, candidates waiting with no news, offer declines, and candidate experience signals if given.
10. **Fairness check**, only with aggregated diversity data the user provides: compare pass rates between groups at each stage, for groups at or above the minimum size. A large gap is a reason to review that stage and escalate (see Limits), never a conclusion about its cause.
11. **Recommend** 3–5 actions, each tied to a bottleneck and its evidence, with an owner by role and how progress will show in the next report. If candidates are waiting without news, suggest `candidate-updates` for the messages, without passing on candidate data from this report.
12. **Check and offer.** Run the checks in Good practice, list data notes and placeholders, suggest charts in words, offer the main tables as a CSV block to paste into a spreadsheet, and offer the headline table for `hr-dashboard`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Hiring report: [period] · [roles or teams]

**Audience:** [HR / leadership / hiring managers] · **Data:** [ATS export / spreadsheet / counts] · **Times:** [time to hire / time to fill], median days · **Minimum group size:** [5]

**Summary:** [3–4 lines: hires against plan, biggest change, main bottleneck, top recommendation]

### Headline metrics
| Metric | This period | Previous period | Change | Note |
|---|---|---|---|---|
| Applications | [n] | [n] | [+/− n] | |
| Hires (accepted offers) | [n] | [n] | [+/− n] | |
| Time to [hire / fill], median days | [d] ([n] hires, range [a–b]) | [d] | [+/− d] | [small number] |
| Offer acceptance | [a of b, %] | [a of b, %] | | |
| Open roles vs plan | [opened / filled / planned] | | | [late: n] |

### Funnel: [all roles / role]
| Stage | Reached | Conversion to next | Median days in stage | In progress | Note |
|---|---|---|---|---|---|
| [Applied] | [n] | [a of b, %] | [d] | [n] | [small number / bottleneck] |
| [Hired] | [n] | | | | |

### By role
| Role | Status | Opened | Applications | Interviews | Offers | Hires | Time to fill | Against plan |
|---|---|---|---|---|---|---|---|---|
| [Role] | [open / filled / paused] | [date] | [n] | [n] | [n] | [n] | [d] | [on track / late / not in plan] |

### Sources
| Source | Applicants | Reached interview | Hires | Applicant → hire | Share of hires |
|---|---|---|---|---|---|
| [Source] | [n] | [n] | [n] | [a of b, %] | [%] |

### Offers
Made [n] · accepted [n] · declined [n] · pending [n]. Decline reasons, as recorded: [reason: n; reason: n] or [not given].

### Fairness check (only with aggregated data provided)
| Stage | Group | Reached | Pass rate | Note |
|---|---|---|---|---|
| [Stage] | [Group, 5 or more] | [n] | [a of b, %] | [gap to review / combined] |

### Bottlenecks
- **[Stage or issue]:** [evidence, with counts] → [effect on hiring]

### Recommendations
| # | Action | Evidence | Owner (role) | How we'll see progress |
|---|---|---|---|---|
| 1 | [Action] | [Bottleneck and figure] | [Role] | [Metric in the next report] |

### Metric definitions
| Metric | Definition used | Source |
|---|---|---|
| [Metric] | [Definition] | [company / default] |

**Data notes:** [missing dates, small numbers, groups combined or left out, duplicates removed]
**Suggested charts:** [for example: bars for people reaching each stage; time to fill per role against plan; hires by source]
**Placeholders to fill:** [list, or "none"]
```

Leave out the comparison columns, plan column, sources and fairness check when that data was not given, and say so in the data notes. Keep the headline metrics and definitions self-contained so they can be pasted into `hr-dashboard`.

## Good practice

- **Aggregate only:** no candidate names, IDs or individual stories in the report, and no judgement of any candidate. Report a reason given by one person only when grouped with others or across roles, so nobody can be recognised.
- **Minimum group size:** never report a group (team, location, demographic group) below [5] people; combine it with a similar group or leave it out, say so, and avoid figures that let readers work out a small group by subtraction (for example the total and every group but one). This covers every line of the output, including checks, reconciliations, notes and explanations: once a group is combined or left out, never show its own figure, or the separate figure of a group it was combined with, anywhere else.
- **Diversity data:** only when the user provides it already aggregated by stage, with the minimum size applied. Never ask for special-category data about individuals, and never infer gender, ethnicity, age or any other characteristic from names, photos, schools or dates.
- **Interviewers are employees too:** report load and feedback times by panel, team or role, share named figures only with the hiring team, and never use them as a performance score.
- **Inclusive language and bias:** neutral wording; don't treat referrals or any channel as better without evidence, and note when most hires come from one narrow channel, since that can narrow the candidate pool.
- **Honest numbers:** show every definition and source, flag small numbers, state weak results as plainly as strong ones, and never present a default as a benchmark.

## Limits and escalation

- Add one line whenever the report uses candidate or demographic data: "Rules on keeping candidate data, using diversity or demographic data and using automated or AI screening tools depend on country; check them for [country] before collecting, keeping or sharing this data." Give no legal conclusions.
- This report describes the process; it is not evidence about any candidate and not, on its own, proof that a process is fair or unfair.
- Recommend an employment lawyer or qualified specialist (data protection where relevant) when:
  - the fairness check shows a much lower pass rate for a protected group at any stage (possible adverse impact);
  - the process uses automated or AI tools to screen, score or reject candidates;
  - a candidate asks to see, correct or delete their data, or complains of discrimination;
  - diversity figures will be published outside the company (for example in a report, tender or job ad).
