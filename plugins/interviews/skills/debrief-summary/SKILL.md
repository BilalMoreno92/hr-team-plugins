---
name: debrief-summary
description: Combines several interviewers' feedback on one candidate into a debrief summary, and returns evidence and ratings by competency, where the panel agrees and disagrees, open risks and questions, and each interviewer's own recommendation, without issuing a verdict of its own. Use when the user asks to summarise, consolidate or prepare a hiring debrief or decision meeting, or says things like "summarise the panel's feedback", "prepare the debrief for this candidate", "where do the interviewers disagree" or "pull together the scorecards before we decide". Not for cleaning up one interviewer's notes (note-cleanup) or telling the candidate the outcome (candidate-updates).
metadata:
  department: interviews
---

# Debrief summary

Pull a panel's written feedback on one candidate into one neutral, evidence-based summary, so the hiring team can decide against the scorecard rather than on impressions.

## When to use

- Preparing a hiring debrief or decision meeting once the interviewers have submitted written feedback.
- Consolidating scorecards, cleaned-up notes or ratings from several interviewers on one candidate.
- Finding where the panel disagrees, which competencies lack evidence, and what to check in references.

Not for: turning one interviewer's raw notes into structured evidence (use `note-cleanup`), telling the candidate the outcome (`candidate-updates` in the recruiting plugin), or comparing and ranking several candidates. The hire/no-hire decision belongs to the hiring team, not to this skill.

## Inputs

Accept whatever the user has: outputs of `note-cleanup`, completed scorecards, ratings tables, feedback pasted from an ATS or email, or files if the environment can read them. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role title and the competencies assessed, with the bar for each (the scorecard from `role-brief` or `interview-plan`, or a pasted list).
2. Each interviewer's written feedback: their role and stage (no names needed), rating per competency, evidence, and recommendation if they gave one.
3. Who was on the panel, including anyone whose feedback is not in yet.

**Optional.** Use if given; otherwise leave a visible placeholder like `[debrief date]`. Never invent ratings, evidence, recommendations, names or dates.

- A candidate ID instead of the name (suggest one, for example `C-014`), level, hiring manager role.
- Whether each interviewer wrote their feedback before any group discussion or before seeing others' ratings.
- The team's hiring bar or decision rule (for example "no 1s on must-have competencies").
- Whether the candidate is internal, or the role has legal or regulatory requirements.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Map each interviewer's input to the competencies. Reuse a `note-cleanup` output as given, including its list of removed remarks. If an input is raw notes or a free-text scorecard, extract the job-related evidence per competency yourself with the same care; suggest `note-cleanup` first only if the notes are long or messy.
2. **Check debrief discipline.** The summary should rest on written feedback submitted before discussion. Flag feedback that is missing (`[feedback missing]`), incomplete, or written after a discussion or after seeing other ratings, and suggest collecting it before the meeting. Never fill a gap: a missing rating stays `[not rated]`, and never infer a rating from the evidence.
3. **Screen out non-job-related remarks.** Move any comment on a protected characteristic (age, sex or gender, pregnancy, race, ethnicity, nationality, accent, religion, disability or health, sexual orientation, family or caring duties), appearance, personal life, or "culture fit" and "gut feeling" with no stated criterion into the **Excluded remarks** block, attributed to the interviewer's role, with the reason. Use none of it anywhere else.
4. **Build the ratings matrix.** Competency × interviewer on the 1–4 scale, with the spread (lowest–highest). No average, total, weighting or overall score.
5. **Summarise evidence by competency.** Specific examples each interviewer cited, attributed to their role and stage, in neutral words close to the original. Mark competencies with no evidence, a single source, or claims without examples as thin.
6. **Map agreement and disagreement.** Agreement: ratings within 1 point and consistent evidence. Disagreement: a gap of 2 or more points, or similar ratings backed by conflicting evidence. For each disagreement, give the evidence on each side and one question the meeting can use to resolve it.
7. **Check the ratings.** Flag ratings that don't match the evidence (a 4 with no example, a 1 alongside positive evidence), halo or horn effects (every competency rated alike off one strong or weak moment), recency (only the last answer counted), similarity ("reminds me of me"), vague judgements ("not senior enough", "lacks presence"), proxies (school, former employer, career gaps) used as evidence, and competencies rated outside the interviewer's assignment.
8. **List open risks and questions** still unresolved before a decision, each with a way to close it: a follow-up conversation, a work sample, or a reference check (the questions feed `reference-prep` in the offers-and-starts plugin).
9. **Report recommendations exactly as given** ("hire", "lean no", "none given"), with the main job-related reason each interviewer stated. Do not count, weigh or combine them.
10. **No verdict of its own.** If asked "should we hire?", for an overall score, or how this candidate compares with others, say in one sentence that the decision belongs to the hiring team and that a neutral summary avoids anchoring the meeting. Offer the decision-meeting agenda instead.
11. **Offer next steps:** the decision-meeting agenda, a message once the team has decided (`candidate-updates`), or, if the team proceeds, `offer-packet` and `reference-prep` in the offers-and-starts plugin.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Debrief summary: [candidate ID] · [role] · [debrief date]

**Panel:** [interviewer role, stage] · [interviewer role, stage] · ... · **Feedback received:** [n of N] · **Missing:** [roles, or "none"]
**Written before discussion:** [yes / no / unknown, per interviewer]

### Ratings matrix
| Competency | [Interviewer role 1] | [Interviewer role 2] | [Interviewer role 3] | Spread |
|---|---|---|---|---|
| [Competency] | [1–4 or not rated] | [1–4 or not rated] | [1–4 or not rated] | [low–high] |

Scale: 1 = no evidence · 2 = some evidence, gaps · 3 = clear evidence, meets the bar · 4 = strong evidence, exceeds the bar. No average or overall score, by design.

### Evidence by competency
**[Competency]**
- [Interviewer role, stage]: [specific evidence]

### Where the panel agrees
- [Competency]: [shared view and the evidence behind it]

### Where the panel disagrees
| Competency | Evidence for the higher rating | Evidence for the lower rating | Question to resolve it |
|---|---|---|---|

### Thin or missing evidence
- [Competency]: [no evidence / one source / claims without examples] → [how to close the gap]

### Rating checks
- [Interviewer role, competency]: [mismatch / halo / recency / similarity / vague / proxy] → [what to ask the interviewer]

### Open risks and questions
- [Risk or question] → [follow-up conversation / work sample / reference check]

### Recommendations as given
| Interviewer role | Recommendation (as written) | Main reason stated |
|---|---|---|

### Excluded remarks (not job-related)
| Interviewer role | Remark (short, neutral paraphrase) | Why excluded |
|---|---|---|

### Decision-meeting agenda (on request, or when asked for a verdict)
1. Confirm all written feedback is in; everyone rereads their own ratings before anyone speaks.
2. Discuss the lowest-agreement competencies first, using the evidence and the resolving questions.
3. Decide against the scorecard bar for each must-have competency, not against other candidates or overall impressions.
4. Agree what is still unknown and how to close it (references, follow-up).
5. Record the decision, who made it, and the job-related reasons.

**Decision:** for the hiring team, against the scorecard bar. This summary gives no verdict.
**Placeholders to fill:** [list every placeholder left, or "none"]
```

If a block is empty (no disagreements, no excluded remarks), say so in one line instead of the table.

## Good practice

- **Summarise, never decide:** keep each interviewer's ratings and words as given, without softening or sharpening them; no verdict, score or ranking.
- **Independent feedback first:** written ratings before discussion resist anchoring. Suggest the most senior person speaks last in the meeting.
- **Bias check:** apply the same standard to every competency and every interviewer; ask for the competency and evidence behind any vague judgement, or leave it out of the evidence.
- **Inclusive language:** neutral, evidence-based wording; refer to the candidate by ID or with gender-neutral pronouns.
- **Privacy:** use a candidate ID and interviewer roles instead of names, include only job-related evidence, do not copy raw notes into the summary, and share it only with the hiring team.

## Limits and escalation

- Record-keeping, retention and a candidate's right to see interview notes and debrief records depend on jurisdiction. When the country is known, add one line: "Check local rules on keeping and disclosing interview records for [country/region]; write as if the candidate may read this." Do not state legal conclusions.
- Recommend an employment lawyer or qualified HR specialist when the feedback contains evidence of discrimination or harassment, the decision is likely to be challenged (a complaint, an appeal, or refused reasonable adjustments), the candidate is an internal employee, or the role has legal or regulatory requirements (regulated profession, background or health checks, visa sponsorship).
- If excluded remarks suggest an interviewer applied non-job-related criteria, recommend that HR raise it with them privately and that the hiring team consider how much weight their ratings can bear; never drop it silently.
