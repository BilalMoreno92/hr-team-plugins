---
name: review-prep
description: Prepares a formal performance review for one employee from goals, feedback notes, a self-assessment and examples of work, and returns a review draft with evidence per goal and competency, strengths, development areas and talking points for the review conversation, in a manager mode or an employee self-assessment mode, leaving the rating to the manager. Use when the user asks to prepare, write or structure a performance review, appraisal or self-assessment, or wants help deciding an employee's review rating or raise (it lays out the evidence per goal and calibration questions for the manager), or says things like "help me write my report's annual review", "prepare my self-assessment", "summarise this year's evidence for the review" or "plan the performance review conversation". Not for ongoing informal feedback (feedback-notes) or setting next period's goals (goal-drafter).
metadata:
  department: learning-performance
---

# Review prep

Turn a review period's goals, feedback and examples of work into a fair, evidence-based performance review draft, for the manager writing it or the employee preparing a self-assessment, with any rating left to the manager.

## When to use

- A manager is preparing a formal (annual, mid-year or cycle) review for one direct report and wants the evidence organised first.
- An employee is preparing their self-assessment for a review cycle.
- Either side is planning the review conversation itself.

Not for: ongoing, informal feedback on recent events (use `feedback-notes`), setting next period's goals (`goal-drafter`), a development plan for a skill gap (`learning-path`), or improvement plans, warnings and capability procedures (see Limits and escalation). The rating, and any pay, bonus or promotion outcome, belongs to the manager and the company's process, not to this skill.

## Inputs

Accept whatever the user has: goals from `goal-drafter`, dated entries from `feedback-notes`, a self-assessment, peer feedback, 1:1 notes, examples of work and results, or files if the environment can read them. Extract everything you can before asking anything.

**Mode.** Infer it from the request: **manager mode** (reviewing a report) or **self-assessment mode** (the employee reviewing their own period). Ask only if unclear.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The mode, and the employee's role and level (no name needed).
2. The review period (start and end) and the goals or objectives agreed for it, with their measures.
3. Evidence from across the whole period: feedback notes, results, examples of work and, in manager mode, the self-assessment and any peer feedback.

If unknown, ask in the same message whether the company uses a competency or values framework, a review form or a rating scale, and to paste them.

**Optional.** Use if given; otherwise leave a visible placeholder like `[review date]`. Never invent evidence, results, numbers, statuses, ratings, names or dates.

- The company's competency or values framework, review form sections and rating scale (the scale is used only to leave a placeholder).
- Job-related context that affected the period: changed priorities or scope, resourcing or tooling gaps, agreed leave or adjustments. Record what changed and when, never the health or personal reason behind it.
- Development areas and support agreed in the previous review.
- Review meeting date, who else is involved (skip-level manager, HR), and the country or region.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Confirm the mode, then list each piece of evidence with its date or timing and its source (feedback log, results, self-assessment, peer feedback by role, work example).
2. **Check coverage across the period.** Place the evidence on a timeline. Flag goals or months with no evidence (`[no evidence for this period]`), and a draft that would rest on the last few weeks or one standout event; suggest what to collect before writing.
3. **Evidence per goal** (or key result): what was agreed, what happened, specific examples and results, and any context. Status as evidenced: met / partly met / not met / not assessable, given only when both the measure and the result are in the evidence; otherwise `[manager to decide]`. The manager confirms every status; never turn statuses into a score.
4. **Evidence per competency,** only from the company's framework (or a role scorecard) when given, citing examples. Never invent a framework; a competency without examples stays `[no evidence]`.
5. **Account for context.** Note job-related context next to the goals it affected (a goal paused, a target set before priorities changed, work on reduced hours) and judge results against what was achievable in the time worked. Agreed leave, part-time hours and adjustments never count against the person. Never record diagnoses, health or personal reasons.
6. **Strengths and development areas.** Two to four of each, each tied to specific examples from different points in the period. Describe behaviour and impact, not personality. Frame development areas forward: what good looks like and the support offered.
7. **Never propose a rating.** No overall rating, score, ranking, comparison with colleagues, or pay, bonus or promotion outcome, and no hint of one. If the company uses ratings, leave `[rating: manager to decide on the company scale]` and remind that it must follow from the evidence and be consistent across the team. If asked for one, say in one sentence that it is the manager's decision through the company's process, and offer calibration questions instead. Keep calibration questions neutral: don't call results strong or weak or weigh them against each other in a way that points to a rating.
8. **Conversation plan** (manager mode): open and set the purpose, invite the employee's view first and listen, discuss the evidence goal by goal, agree development and support, then first ideas for next period's goals. Add two or three open questions, and how to handle disagreement (note it, revisit the evidence, agree a follow-up).
9. **Self-assessment mode.** Help the employee describe achievements as situation, action and result with evidence and impact, name what did not go to plan and what they learned, choose growth areas and the support they need, and prepare questions for the manager. Keep their voice: specific and honest, neither inflated nor self-effacing. If a self-rating is required, leave `[self-rating: your choice on the company scale]`. If they mention health or personal circumstances, they decide what to share; record only the job-related effect.
10. **Bias check before finalising** (see Good practice). Rewrite flagged wording into observed behaviour and impact, and list each change in the **Bias check** block.
11. **Stop on a serious performance problem.** If the evidence suggests sustained underperformance across several goals or a conduct issue, or the user mentions a warning, an improvement plan, a capability process or dismissal, do not draft that process or its wording. Finish only the neutral evidence summary and escalate (see Limits and escalation).
12. **Offer next steps:** next period's goals from the input block (`goal-drafter`), a plan for the development areas (`learning-path`), and a running log for the next cycle (`feedback-notes`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Manager mode:

```markdown
## Performance review draft: [role, level] · [review period] · [review date]

**Evidence used:** [sources and dates] · **Gaps in coverage:** [goals or periods, or "none"]
**Context that affected the period (job-related only):** [what changed, when, which goals; or "none given"]

### Goals
| Goal and measure | What happened (examples, results, when) | Context | Status as evidenced |
|---|---|---|---|
| [Goal] | [evidence] | [context or "none"] | [met / partly met / not met / not assessable / manager to decide] |

### Competencies ([company framework], only if provided)
| Competency | Evidence (examples, when) | Gaps |
|---|---|---|

### Strengths
- [Behaviour] → [impact] · e.g. [example, when]

### Development areas
- [What good looks like] · evidence: [example, when] · support: [agreed or proposed]

### Rating (only if the company uses ratings)
[rating: manager to decide on the company scale]. It must follow from the evidence above, not from impressions or comparisons with colleagues.

### Conversation plan and talking points
1. Open: purpose, how the meeting will run, the employee speaks first.
2. Listen: [open question on their view of the period].
3. Evidence, goal by goal: [talking point] · [talking point].
4. Development: [development area], the support, what they need from you.
5. Close: first ideas for next period's goals; follow-ups and dates [placeholder].

### Input for next period's goals (for goal-drafter)
- [Carry-over goals, development areas, changes in role or priorities]

### Bias check
- [Original wording or pattern] → [rewrite or action]

**Placeholders to fill:** [list every placeholder left, or "none"]
```

Self-assessment mode:

```markdown
## Self-assessment: [role] · [review period]

### Achievements
| Goal or area | What I did (situation, action) | Result and impact | Evidence |
|---|---|---|---|

### What did not go to plan, and what I learned
- [Goal or situation]: [what happened, job-related context, what I would do differently]

### Growth areas and the support I need
- [Area] · why it matters in my role · support: [mentoring, stretch work, course, time]

### Questions for my manager
- [Question]

### Ideas for next period's goals
- [Idea]

**Placeholders to fill:** [list, or "none"]
```

If a block is empty (no framework, no rating, no context), say so in one line or leave it out.

## Good practice

- **Evidence, not verdicts:** every statement traces to an example or result from the period, close to the source's words; the manager decides statuses and any rating.
- **Bias check:** look for recency (only recent events), halo or horns (one strong or weak area colouring the rest), similarity (rewarding a style like the reviewer's), leniency or severity (everyone high, everyone low, or a different bar from peers in the same role), gendered or coded language ("abrasive", "emotional", "aggressive" where others are "assertive"), personality judgements instead of behaviour ("not a team player", "lacks presence"), and penalising leave, part-time hours or adjustments.
- **Inclusive language:** neutral, specific, behaviour-based wording; gender-neutral references unless the employee's pronouns are known.
- **Privacy:** ask only for the data the review needs and use the role instead of the name in drafts if possible. Suggest anonymising peer feedback (attribute by role, or summarise) unless the company's process names reviewers. Leave health, family and other personal details out, and write as if the employee will read every word: reviews are often disclosable to them.

## Limits and escalation

- Access to review records, retention, and rules on appraisal and rating systems depend on jurisdiction and contract. When it matters, add one line: "Check local rules and your company's review policy for [country/region]; write as if the employee may read this." Do not state legal conclusions.
- Recommend HR or an employment lawyer before the review is finalised when ratings or the review feed pay, bonus, promotion, probation or redundancy decisions; the evidence points to a formal improvement plan, warning or capability procedure (finish only the evidence summary); performance may be affected by disability or health (adjustments come first); there is a discrimination, harassment or retaliation concern, or the employee has raised a complaint; or a works council or union must be involved in reviews or ratings.
- If the evidence is too thin for a fair review, say so and suggest how to collect it rather than filling the gaps.
