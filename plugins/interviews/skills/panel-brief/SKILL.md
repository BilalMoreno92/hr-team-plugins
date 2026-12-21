---
name: panel-brief
description: Prepares a briefing for the interview panel of one role from an interview plan and question bank, and returns a one-page brief per interviewer with their stage, the competencies they own, their questions, scoring guidance, timing and the do's and don'ts of fair, lawful questioning. Use when the user asks to brief, prepare or align interviewers, or says things like "prepare the panel for tomorrow's interviews", "write a briefing for each interviewer", "who asks what in our interview loop" or "remind interviewers which questions to avoid". Not for designing the process (interview-plan) or summarising results after the interviews (debrief-summary).
metadata:
  department: interviews
---

# Panel brief

Give every interviewer on one role's panel a one-page brief, so each knows what to assess, what to ask, how to score and what never to ask, and the panel covers every competency exactly as planned.

## When to use

- Before a round of interviews, to prepare each interviewer for their stage.
- Aligning a panel on who assesses which competency, so nothing is skipped or assessed twice by accident.
- Reminding interviewers of fair, lawful questioning and how to submit feedback.

Not for: designing stages, panel and timing (use `interview-plan`), writing questions and scoring anchors (`question-bank`), tidying one interviewer's notes afterwards (`note-cleanup`) or combining the panel's feedback (`debrief-summary`).

## Inputs

Accept whatever the user has: the output of `interview-plan` and `question-bank`, a scorecard from `recruiting:role-brief`, pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The role (title, team) and its competencies, ideally with what "strong" looks like for each.
2. The panel: each interviewer by role title, and the stage and competencies each one owns. If only a scorecard is given, propose an allocation and ask the user to confirm it.
3. Each stage's format and length (for example a 45-minute video call or a work-sample review).

**Optional.** Use if given; otherwise leave a visible placeholder like `[feedback deadline]`. Never invent interviewer names, dates, times, links or company rules.

- Questions and probes per competency (from `question-bank`). If missing, put `[Run question-bank or paste questions for this competency]` in their place.
- Scoring scale and anchors (default: the 1–4 scale from `role-brief`).
- Interview dates, time slots, location or video link, and who greets the candidate.
- How and by when to submit feedback (form or tool, deadline, debrief date).
- Reasonable adjustments the candidate requested: only what interviewers must do, never the reason.
- Country of employment, and any company interview guidelines.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, ask only for missing required items. Reuse the plan, questions and anchors as given; do not rewrite them except to fix the problems found in steps 2 and 3.
2. **Check coverage.** Map competencies to interviewers. Flag any competency nobody owns, overlaps that look accidental (a deliberate cross-check is fine), more competencies than the slot can cover (roughly 10–15 minutes each), and questions that test no listed competency.
3. **Screen the questions.** Remove or reword any question that touches a topic in the fair-questioning list, asks for information not needed to assess the competency, or would not be asked of every candidate. Record each change.
4. **Write the panel overview:** the role in 2–3 lines, the process at a glance, the ownership table, logistics placeholders and feedback rules.
5. **Write one brief per interviewer,** identified by role title or `[interviewer name]`, using only the competencies they own. Build a running order whose timings add up to the slot length: welcome, questions by competency, candidate's questions, close.
6. **Script the opening and close.** Opening: who they are, what the session covers, that every candidate gets the same structured questions, that they will take notes, and the time left for the candidate's questions. Close: next steps and timeline exactly as given (or placeholders), who will be in touch, and no hint about the outcome.
7. **Add the shared rules:** fair questioning and feedback discipline (see the template). They go with every brief sent on its own.
8. **List changes and placeholders,** then offer next steps: after the interviews, clean up each interviewer's notes with `note-cleanup`, then combine them with `debrief-summary`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Panel overview: [Job title], [Team]

**Role:** [2–3 lines: purpose and what success looks like]
**Process:** [Stage 1] → [Stage 2] → [Stage 3] · **Interview dates:** [dates] · **Debrief:** [debrief date]

| Interviewer | Stage and slot | Competencies owned | Format and length |
|---|---|---|---|
| [Interviewer role or name] | [Stage], [time slot] | [Competency A, Competency B] | [Video call, 45 min] |

**Logistics:** [location or video link] · [who greets the candidate] · [candidate materials interviewers receive]
**Feedback:** submit in [form or tool] by [feedback deadline], before the debrief.
**Coverage check:** [gaps or overlaps found, or "every competency is owned once"]

---

## Brief: [Interviewer role or name], [Stage]

**Slot:** [date, time slot] · **Length:** [minutes] · **Format:** [format]
**You assess:** [Competency A], [Competency B]. Do not score other competencies.

### Running order
| Time | What |
|---|---|
| 0–5 min | Welcome and opening script |
| 5–[x] min | [Competency A] questions |
| [x]–[y] min | [Competency B] questions |
| [y]–[end − 5] min | Candidate's questions |
| Last 5 min | Close |

### Your questions
**[Competency A]:** what "strong" looks like: [definition]
1. [Question] · Probes: [probe 1]; [probe 2]

### Scoring
[Scale and anchors per competency, for example 1 = no evidence · 2 = some evidence, gaps · 3 = clear evidence, meets the bar · 4 = strong evidence, exceeds the bar]

### Opening and close
- **Open:** [script]
- **Close:** [script with next steps and timeline]

**Adjustments to honour:** [what to do, or "none requested"]

---

## Rules for every interviewer

**Do not ask about:** age or date of birth · pregnancy, family plans or childcare · marital or civil status · health or disability (you may ask whether they can do the job's essential tasks, with adjustments if needed) · religion or beliefs · nationality, ethnic origin or accent (right to work is a yes/no check handled by [recruiter or HR contact]) · sexual orientation or gender identity · union membership or political views · salary history where restricted · criminal record unless HR has confirmed it is lawful and relevant.

**If the candidate volunteers any of this:** do not follow up or write it down, steer back to the job, and do not let it affect your score. If they mention a need for an adjustment, note only the need and pass it to [recruiter or HR contact].

**Feedback discipline:**
- Write down what the candidate said and did, not impressions.
- Score each competency you own against the anchors, on your own, before talking to anyone else on the panel.
- "No evidence" is a valid rating: do not guess.
- Submit by [feedback deadline], before the debrief.
- No "culture fit" or "gut feeling" ratings unless the company has a written, job-related criterion; then score it like any competency.

**Changes made to the questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Inclusive language:** refer to the candidate as "the candidate" or by name with "they"; identify interviewers by role title unless the user gives names.
- **Bias check:** every candidate at a stage gets the same core questions and scale; probes go deeper, they do not open new topics. Remind interviewers that rapport, similarity, polish and accent are not evidence. Suggest a varied panel where possible.
- **Privacy:** interviewers need the role, the scorecard and only the candidate details their stage uses (for example the work sample). Do not include CV details, photos or personal data beyond that; suggest using a candidate code or first name in shared briefs. Share adjustments as actions, never as a diagnosis.
- **Notes:** remind interviewers to keep notes professional and job-related; in some countries candidates can request them.
- **Conflicts of interest:** if an interviewer knows the candidate personally, suggest swapping them or flagging it before the interview.

## Limits and escalation

- What interviewers may ask, how notes must be kept and who can request them depend on jurisdiction. When the country is known, add one line: "Check the interview rules for [country/region] before the interviews." Do not state legal conclusions.
- Recommend an employment lawyer or qualified HR specialist when a question relies on a genuine occupational requirement, the process includes health, background or criminal record checks, right to work goes beyond a yes/no check, a psychometric or aptitude test is used, or a candidate raises a complaint about how they were interviewed.
