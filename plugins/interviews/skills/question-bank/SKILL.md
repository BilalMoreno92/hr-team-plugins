---
name: question-bank
description: Writes structured interview questions for one role from a scorecard, role brief or interview plan, and returns behavioural and situational questions per competency with follow-up probes, 1–4 scoring anchors and work-sample ideas. Use when the user asks for interview questions, follow-up probes, scoring rubrics or work-sample prompts, or says things like "give me interview questions for a customer success manager", "what should I ask to test ownership", "write behavioural questions for this scorecard" or "add scoring anchors to these questions". Not for designing the stages (interview-plan) or preparing the panel (panel-brief).
metadata:
  department: interviews
---

# Question bank

Give interviewers the same job-related questions, follow-up probes and scoring anchors for one role, so every candidate is assessed on the same evidence against the same bar.

## When to use

- Writing interview questions for a role from a scorecard, role brief or interview plan.
- Adding follow-up probes, scoring anchors or work-sample ideas to questions the team already has.
- Checking draft interview questions for fairness before they are used.

Not for: deciding the stages, interviewers and timing (use `interview-plan`), preparing each interviewer's one-page brief (`panel-brief`), tidying notes after an interview (`note-cleanup`), or defining the role and its scorecard (`recruiting:role-brief`).

## Inputs

Accept whatever the user has: a scorecard from `recruiting:role-brief`, the output of `interview-plan`, a list of competencies, a job description, their own draft questions, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Job title and level or seniority.
2. The competencies to assess, ideally with what "strong" looks like for each. If the user only has a role description or responsibilities, do not ask: derive 4–6 provisional competencies from it and flag them as provisional.

**Optional.** Use if given; otherwise leave a visible placeholder like `[stage length]`. Never invent company facts, products, customers or policies.

- Interview stages, which competencies each covers and how long each lasts (from `interview-plan`).
- Which competencies are technical or functional skills.
- Company context to make scenarios realistic: what the company does, typical customers or situations the role faces.
- The user's own draft questions, to check and improve.
- Country of employment, when checking questions that may touch legally sensitive topics.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Reuse scorecard competency names, definitions and the 1–4 scale exactly as given. If an `interview-plan` is given, keep its stages and its competency-to-stage mapping. If competencies were derived from a role description, mark each "(provisional)" and ask the user to confirm them with the hiring manager before interviews start.
2. **Sort the competencies.** Behaviours and ways of working (ownership, communication, collaboration, problem-solving, customer focus) get questions. Technical or functional skills (coding, financial modelling, writing, design, a specific trade) get work-sample ideas only; do not write deep discipline-specific technical questions. A competency can get both.
3. **Fit the time.** One main question with probes takes about 10–15 minutes. If a stage has more competencies than time, say so and suggest moving some to another stage in `interview-plan` rather than cramming.
4. **Write 1–2 main questions per competency.** One behavioural question about past experience ("Tell me about a time…", answered STAR-style: situation, task, action, result) and, where useful, one situational question: a realistic, role-specific scenario ("Imagine a customer…, what would you do?"). One competency per question, open and neutral, with no hint of the "right" answer.
5. **Add 2–3 follow-up probes per main question.** Behavioural probes get to the candidate's own actions and results ("What did you personally do?", "What was the outcome, and how did you know?", "What would you change next time?"). Situational probes test reasoning ("What would you check first?", "What would make you change your approach?").
6. **Write scoring anchors.** For each competency, describe observable answer signals at each level of the 1–4 scale, from the scorecard's definition of "strong". Level 3 is the hiring bar. Anchors describe what the candidate said or did, never personality or impressions.
7. **Suggest work samples for technical skills.** For each: the task, a time box (prefer under 90 minutes, done in the interview or a short take-home; longer or real business work should be paid or avoided), what the candidate receives, criteria mapped to 1–4, and that a subject-matter expert should review the task and score it.
8. **Check the user's questions** if they pasted any: flag and rewrite ones that are leading, hypothetical with no link to the role, trick or brainteaser questions, or that touch protected characteristics, family plans or childcare, age, health or disability, nationality or origin, religion, union membership, or salary history where asking is restricted. Rewrite each into a job-related question, or drop it.
9. **Check coverage and consistency.** Every competency has at least one question or work sample. Every candidate for the role gets the same core questions in the same order; probes may vary, the anchors do not.
10. **Offer next steps:** turn the bank into one-page interviewer briefs (`panel-brief`), or adjust stages (`interview-plan`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Question bank: [Job title] ([Level])

**Source:** [scorecard / interview plan / role description] · **Provisional competencies:** [list, or "none"]
**Rating scale:** 1 = no evidence · 2 = some evidence, gaps · 3 = clear evidence, meets the bar · 4 = strong evidence, exceeds the bar

### [Stage name, length] (repeat per stage; one section if there is no plan)

#### Competency: [Competency] — [what "strong" looks like]

**Q1 (behavioural):** [Question]
- Probe: [follow-up]
- Probe: [follow-up]

**Q2 (situational, optional):** [Scenario and question]
- Probe: [follow-up]
- Probe: [follow-up]

| Rating | Observable answer signals |
|---|---|
| 1 | [No relevant example, vague or only "we", or approach that would not work] |
| 2 | [Partial example, unclear own role or result, some gaps] |
| 3 | [Specific example, clear own actions and result, meets the bar] |
| 4 | [Exceeds the bar: harder context, measurable impact, learning applied] |

### Work-sample ideas (technical and functional skills)

| Skill | Task | Time box | Candidate receives | Scoring criteria (1–4) |
|---|---|---|---|---|
| [Skill] | [What to do] | [minutes] | [brief, data, tools] | [what 3 and 4 look like] |

### Questions to avoid (only if the user pasted questions)

| Original question | Issue | Rewrite |
|---|---|---|
| [Question] | [Why it is a problem] | [Job-related alternative, or "drop"] |

**Coverage:** [each competency → question or work sample] · **Placeholders to fill:** [list, or "none"]
```

## Good practice

- **Inclusive language:** plain, literal wording that works for non-native speakers; no idioms, sports or culture-bound references, jargon the role does not need, or gendered examples.
- **Bias check:** no trick questions, brainteasers or "culture fit" questions. Let candidates draw examples from outside paid work (studies, volunteering, caring, personal projects) and do not penalise career gaps. Score each answer against the anchors before comparing candidates.
- **Accessibility:** offer questions or work-sample briefs in writing on request, and allow reasonable adjustments to time and format.
- **Privacy:** the bank needs no candidate personal data. No question should invite candidates to disclose personal circumstances.
- **Honesty:** if a competency is too vague to write anchors for, say so and suggest a sharper definition rather than writing generic anchors.

## Limits and escalation

- What interviewers may lawfully ask (for example about salary history, right to work, health, criminal records or family status) depends on jurisdiction. When the country is known, add one line: "Check that these questions are lawful in [country/region] before using them." Do not state legal conclusions.
- Recommend an employment lawyer or qualified HR specialist when the process uses psychometric or AI-scored assessments, medical or physical fitness tests, background or criminal record checks, a genuine occupational requirement, a regulated profession, or when a candidate requests adjustments or complains about a question.
