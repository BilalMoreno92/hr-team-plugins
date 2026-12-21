---
name: note-cleanup
description: Turns one interviewer's raw notes on one candidate into clean, structured evidence mapped to the role's competencies, and returns tidy notes per competency, the interviewer's ratings and recommendation as given, gaps to follow up, and a separate list of irrelevant or biased remarks that were removed. Use when the user asks to clean up, structure, tidy or write up interview notes or a scorecard, or says things like "tidy up my interview notes", "turn these scribbles into a scorecard", "write up my feedback on this candidate" or "map my notes to the competencies". Not for combining several interviewers' feedback (debrief-summary) or messages to the candidate (candidate-updates).
metadata:
  department: interviews
---

# Interview note cleanup

Turn one interviewer's raw notes on one candidate into faithful, structured evidence per competency, ready for the debrief, and set aside any remark that must not influence the decision.

## When to use

- Tidying rough notes, scribbles, a voice-memo transcript or a half-filled scorecard after an interview.
- Mapping one interviewer's notes to the role's competencies before the debrief.
- Checking notes for irrelevant or biased remarks before they are shared or stored.

Not for: combining several interviewers' feedback on a candidate (use `debrief-summary`), writing to the candidate (`candidate-updates` in the recruiting plugin), writing interview questions (`question-bank`) or briefing interviewers beforehand (`panel-brief`).

## Inputs

Accept whatever the user has: handwritten or typed notes, a transcript excerpt, a partly filled scorecard, or a file if the environment can read one. The competencies can come from the scorecard in `recruiting:role-brief`, `question-bank` or `panel-brief`, or be pasted by hand. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The raw notes from one interviewer on one candidate, as written. If notes from several interviewers arrive together, ask which one to clean first: this skill handles one at a time.
2. The competencies this interview assessed: the scorecard, or a list with what "strong" looks like. If there is none, offer to group the notes by theme instead, and flag that themes make ratings hard to compare across interviewers.
3. The interviewer's ratings and overall recommendation, only if the notes don't show whether they rated. If they have not rated, mark `[not rated]`.

**Optional.** Use if given; otherwise leave a visible placeholder like `[interview stage]`. Never invent names, dates, ratings or evidence.

- Role title, interview stage or type, interview date, interviewer's name or role.
- The rating scale and the questions asked (from `question-bank` or `panel-brief`).
- A candidate ID. Suggest replacing the candidate's name with an ID (for example "Candidate B-07") before pasting; if the name appears anyway, use the ID in the output.
- Country or region of the role, for the note on keeping and disclosing records.

If the user only wants a quick tidy-up, skip questions 2 and 3, group by theme and flag what is missing.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items.
2. **Split the notes into single observations.** Separate what the candidate said or did (evidence) from the interviewer's interpretation and from logistics. Expand shorthand only when the meaning is certain; otherwise keep the original words and mark them `[unclear: "…"]`.
3. **Screen every observation before mapping it.**
   - *Remove* remarks about protected characteristics or their proxies (age, "seems old", "has kids", family plans, pregnancy, accent, appearance, religion, nationality or origin, health or disability, sexual orientation, gender identity, marital status), "not a culture fit" or "wouldn't fit in" without a defined, job-related criterion, and anything else unrelated to the job. Do not reword them into neutral language: take them out of the clean notes and list them, as written, in the removed-remarks block with the reason.
   - *Flag* vague judgements with no evidence behind them ("great vibe", "not senior enough", "smart", "lacks presence", "reminds me of me") and suggest a question that asks the interviewer for the underlying evidence. Keep them out of the competency evidence.
4. **Map the evidence to competencies.** Write each observation as observable evidence: the situation, what the candidate did or said, their own part in it ("I" or "we", if recorded) and the result. Keep the interviewer's meaning exactly: never add details, strengthen ("good" to "excellent") or soften ("weak" to "developing"). Quote the interviewer's words when the wording matters. If one observation clearly supports two competencies, list it under both.
5. **Keep other job-relevant notes.** Notes that are relevant to the job but match no listed competency (the candidate's questions, availability, notice period, stated motivation) go under "Other job-relevant observations", unscored.
6. **Copy ratings and recommendation exactly as given**, on the interviewer's scale. Never infer, average, round, convert or fill in a rating; use `[not rated]` when one is missing. If a rating seems at odds with the evidence (a 4 with no evidence, a "no hire" with only positive notes), leave it unchanged and list it as a question for the interviewer.
7. **Flag gaps.** For each competency with no evidence, only a judgement, or a single thin line, say what is missing and suggest a follow-up: ask the interviewer for an example, or cover it in a later stage.
8. **Offer next steps:** confirm the open points with the interviewer, clean up the next interviewer's notes, then paste all the cleaned notes into `debrief-summary`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Interview notes: [Candidate ID] · [Role title]

**Interviewer:** [Interviewer name or role] · **Stage:** [Interview stage] · **Date:** [Interview date]
**Competencies from:** [role-brief / question-bank / panel-brief scorecard, user's list, or "no scorecard: grouped by theme"]
**Rating scale:** [Scale as given, or "not stated"]

### [Competency 1]
- [Evidence: situation, what the candidate did or said, result]
- [Evidence]

**Interviewer's rating:** [Rating as given, or [not rated]]

### [Competency 2]
[Same structure. If there is no evidence: "No evidence recorded."]

### Other job-relevant observations
- [Observation, not scored, or "none"]

### Interviewer's overall recommendation
[Exactly as given, or [not rated]]

### Gaps to follow up
| Competency or note | What is missing | Suggested follow-up |
|---|---|---|
| [Competency] | [No evidence / judgement only / thin evidence / rating at odds with notes / unclear note] | [Question for the interviewer, or cover in a later stage] |

### Judgements that need evidence
| Interviewer's words | Ask the interviewer |
|---|---|
| "[Vague judgement]" | "[What did the candidate say or do that showed this?]" |

**Placeholders to fill:** [list every placeholder left, or "none"]

---

## Removed remarks: for your review, never evidence

| Remark as written | Why it was removed |
|---|---|
| "[Remark]" | [Protected characteristic or proxy: … / not job-related / "culture fit" with no defined criterion] |

These remarks must not influence the hiring decision. Interview notes, including the original raw notes, may be disclosed to the candidate (for example after a data access request) or in a dispute.
```

Everything above the line is the clean, paste-ready input for `debrief-summary`. Keep the removed-remarks block separate and review it first; if the user passes it on, `debrief-summary` lists it as excluded remarks and uses none of it as evidence. If nothing was removed or flagged, say so in one line instead of the table. With no scorecard, title the sections by theme and keep the "no scorecard" flag.

## Good practice

- **Faithful, not flattering:** the notes belong to the interviewer. You restructure and clarify; you never decide, rate or recommend.
- **Evidence over impressions:** prefer specific behaviours, examples, results and the candidate's own words. Watch for halo or horns effects, first impressions, similarity to the interviewer, contrast with the previous candidate, and judging fluency or accent beyond the role's real language needs.
- **Independence:** each interviewer should finish their notes and ratings before seeing anyone else's feedback, so the debrief compares independent views.
- **Inclusive language:** neutral wording; refer to the candidate by ID or as "the candidate", and use pronouns only if the candidate stated them.
- **Reasonable adjustments:** if the notes mention an adjustment the candidate asked for or used, keep it out of the evaluation and list it in the removed block.
- **Privacy:** keep only what is needed to assess the candidate against the role; leave out contact details and anything found outside the interview (social media, hearsay, unrequested references).

## Limits and escalation

- How long interview notes may be kept, and whether candidates can see them, depend on jurisdiction and company policy. When the country is known, add one line: "Check the record-keeping and data-access rules for [country/region] before storing or sharing these notes." Do not state legal conclusions.
- Do not advise deleting or editing the original notes once a data access request, complaint or dispute exists; that is a question for HR or counsel.
- Recommend involving an HR lead and an employment lawyer when the notes suggest discrimination, harassment or improper questions during the interview (for example about family plans, health or religion), when the candidate has made a data access request or complaint, when the hiring decision is disputed or likely to be challenged, or when a requested adjustment may not have been provided.
