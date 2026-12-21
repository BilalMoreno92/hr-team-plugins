---
name: case-notes
description: Turns notes, messages and statements about an employee relations matter (a grievance, conduct concern, investigation or dispute) into factual, neutral case notes, and returns a dated chronology, the issues raised, evidence held and missing, people involved by role, a next-steps checklist and open questions, without conclusions about guilt or outcome letters. Use when the user asks to document, organise or summarise an employee relations case, or says things like "help me document this grievance", "organise the notes from this investigation", "build a timeline of what happened with this complaint" or "what should I record about this conduct issue". Not for listing the legal risks (counsel-flags) or day-to-day performance feedback (feedback-notes).
metadata:
  department: policy-handbook
---

# Case notes

Turn the raw material on one employee relations matter into factual, neutral case notes for the person who owns the case: who is involved by role, a dated chronology, the issues and responses as stated, the evidence held and missing, and a next-steps checklist, without deciding anything.

## When to use

- A grievance, complaint or conduct concern has been raised and the case owner needs a clean record before the next step.
- During an investigation: organising interview notes, statements, emails and chat messages into one chronology.
- Updating an existing case record when new material arrives.
- A matter noted in `feedback-notes` ("Factual notes for HR") is becoming formal.

Not for: listing the legal and risk points to raise with an employment lawyer (use `counsel-flags`), day-to-day performance feedback or 1:1 notes (`feedback-notes` in the learning-performance plugin), writing or changing a grievance, disciplinary or harassment policy (`policy-draft`, `handbook-update`), or deciding the outcome. Outcome, warning, disciplinary and dismissal letters are out of scope: see Limits and escalation.

## Inputs

Accept whatever the user has: notes, emails, chat messages, meeting or interview notes, written statements, earlier notes from this skill, the "Factual notes for HR" table from `feedback-notes`, or a file if the environment can read one. Extract everything you can before asking anything. Suggest replacing names with IDs before pasting (for example "Employee A", "Witness 1", "Manager M"); if names appear anyway, use IDs in the output.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The material itself, as written or received, with dates where known. Quotes and statements stay in the original words.
2. The type of matter (grievance, conduct concern, investigation, dispute, other), who raised it and who or what it is about, by role or ID, and how it was raised (in writing, verbally, anonymously).
3. Who owns the case (role) and the stage: just raised, informal resolution, under investigation, awaiting a decision, or closed.
4. The company's own procedure for this type of matter (grievance, disciplinary, harassment or whistleblowing policy), pasted or summarised, or "none". Without one, the checklist uses generic steps marked `[to confirm against your procedure]`.

**Optional.** Use if given; otherwise leave a visible placeholder like `[case ID]`. Never invent names, dates, events, quotes or policies.

- Case ID (suggest a format such as `ER-[year]-[number]`), date opened, confidentiality marking, who may see the notes.
- The investigator's role, and whether they are independent of the matter.
- Support the company offers (an employee assistance programme, a named HR contact), time limits in the policy, and any request for confidentiality or adjustments from the people involved.
- Country or region, for the jurisdiction line and for `counsel-flags`.

If the user only wants a quick draft, skip questions 2–4, build the notes from the material and mark the gaps as placeholders. The screening in step 2 always applies.

## Steps

1. **Gather.** Read everything. Give each person an ID and a role in the case (raised the concern, concern is about, witness, manager, investigator) and use them consistently. The key linking IDs to names stays with the case owner, outside the notes.
2. **Screen for urgent triggers first:** a risk to anyone's safety, violence or threats, possible criminal conduct, whistleblowing (a report of wrongdoing such as fraud, safety or legal breaches), harassment (including sexual harassment) or discrimination allegations, a senior leader or the case owner involved, or a minor involved. If any applies, add the urgent banner and recommend contacting HR and an employment lawyer now, and emergency services first if anyone is in immediate danger. Then continue with the notes.
3. **Hold the line: record, never decide.** No view on whether something happened, who is credible, whether an allegation is upheld, whether conduct meets a legal or policy definition (harassment, discrimination, misconduct), or what outcome or sanction fits. No speculation about motives, character, health or private life. No comment on how strong, relevant or convincing any account or defence is (for example that a statement "doesn't answer the complaint"): record what each person said, and list what is still missing as a gap. If asked for any of these, or for an outcome, warning, disciplinary or dismissal letter, decline briefly and point to HR and an employment lawyer.
4. **Build the chronology.** Split the material into single events and order them by date. For each: date and time as given (`approx.` or `[date unknown]`, never a guess), what happened in neutral terms, the source (document, message, or person by ID), and who recorded it and when. Mark the type:
   - **Documented:** shown by a document, message or record held.
   - **First-hand:** what a person says they saw, heard, said or did themselves.
   - **Reported:** what someone says another person told them (hearsay); record who told whom.
   - **Opinion:** a view, feeling or characterisation ("felt intimidated", "was rude"). Keep it quoted and attributed, as that person's view, never as fact.
5. **Record the issues as stated.** Number each issue, quote or paraphrase it faithfully and attribute it ("Employee A states that…"), with the date and how it was raised. Never adopt it as fact, merge, strengthen, soften or relabel it (for example "rude comments" as "harassment"): classifying is for HR and counsel. Record each response the same way, or "not yet sought".
6. **List the evidence.** Held: each document, message or statement, with date, source, who holds it, the issue it relates to and, for statements, whether the person confirmed them as accurate. Missing or to request: items the material mentions but that are not held (an email referred to, a witness named but not spoken to, a record of a meeting). Never suggest accessing personal devices or accounts or monitoring anyone; mark any such idea `[check local law / policy: monitoring and data access]` for HR and counsel.
7. **Note gaps and inconsistencies neutrally,** side by side and attributed ("Employee A's account of [date] says…; the email of [date] shows…"), without resolving them or saying who is right. Turn them into open questions for the investigator.
8. **Draft the next-steps checklist.** Follow the company's procedure, using its steps, names and time limits as written; without one, use the generic steps below, marked `[to confirm against your procedure]`. Recommend an investigator who is impartial: not involved, not a witness and, where possible, outside both parties' reporting lines.
9. **Check the wording** against Good practice, list what was left out of the notes and why, and list every placeholder.
10. **Offer next steps:** update the notes as new material arrives (append, keep earlier entries unchanged, date the update), and paste them into `counsel-flags` to prepare the legal and risk points for an employment lawyer.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Case notes: [case ID] · [type of matter]

> **Confidential: [marking, e.g. "HR restricted: case owner and investigator only"].** Factual record, no findings. These notes may be seen by the people involved or used in proceedings.
> **Urgent: [trigger type].** Contact HR and an employment lawyer now[; emergency services first if anyone is in danger]. [Include only if a step 2 trigger applies.]

**Opened:** [date] · **Case owner:** [role] · **Investigator:** [role, or "not appointed"] · **Stage:** [stage] · **Procedure:** [company policy, or "none given"] · **Updated:** [date], version [n]

### People involved
| ID | Role in the case | Job role | Notes |
|---|---|---|---|
| Employee A | Raised the concern | [job role] | [e.g. asked for confidentiality, or "none"] |
| Employee B | Concern is about | [job role] | [none] |
| Witness 1 | Named by Employee A | [job role] | [not yet spoken to] |

### Chronology
| # | Date and time | What happened (facts only) | Source | Type | Recorded by, on |
|---|---|---|---|---|---|
| 1 | [YYYY-MM-DD hh:mm / approx. / date unknown] | [neutral description] | [document, message or person ID] | [Documented / First-hand / Reported by [ID] / Opinion of [ID]] | [role, date] |

### Issues raised and responses (as stated, not findings)
| # | Issue as stated | Raised by, date, how | Response as stated | Response by, date |
|---|---|---|---|---|
| 1 | "[quote]" or [faithful paraphrase] | [ID, date, written / verbal / anonymous] | [response, or "not yet sought"] | [ID, date] |

### Evidence held
| Item | Date | Source, held by | Issue # | Confirmed by its author? |
|---|---|---|---|---|

### Evidence missing or to request
| Item | Mentioned by | Why it may be relevant | Request from (role) |
|---|---|---|---|

### Gaps and inconsistencies (noted, not resolved)
- [Attributed, side-by-side description, or "none noted"]

### Next steps checklist
Following: [company procedure / generic steps, to confirm against your procedure]
- [ ] Acknowledge receipt to [ID] and explain the process by [date] [check local law / policy: time limits]
- [ ] Confirm the case owner and an impartial investigator who is not involved in the matter
- [ ] Inform the person the concern is about when the procedure says, and give them the chance to respond to each issue
- [ ] Consider interim measures (for example separating the parties): decision for HR and counsel; never a sanction, and never to the detriment of the person who raised the concern
- [ ] Offer support to everyone involved: [employee assistance programme, if the company has one] · [HR contact]
- [ ] Interview plan for the investigator: who (by ID), in what order, topics per issue, with open, non-leading questions
- [ ] Right to be accompanied at formal meetings [check local law] [and company policy]
- [ ] Preserve evidence: keep originals unchanged; nothing deleted or edited once the matter is raised
- [ ] Remind everyone involved of confidentiality, and that no one may be treated less favourably for raising a concern or giving evidence
- [ ] Keep both parties informed of progress and timing [check local law / policy: time limits]
- [ ] Review with HR and an employment lawyer before any formal step; prepare the points with `counsel-flags`

### Open questions
- [Question for the case owner or investigator]

**Special-category information:** [none recorded / what, and why the case needs it: restrict access]
**Placeholders to fill:** [list every placeholder left, or "none"]

---

## For the case owner: left out of the notes
| Left out or reworded | Why |
|---|---|
| "[text]" | [Speculation about motive / private life / not relevant to the issues / special-category information the case does not need / loaded wording replaced with …] |

Leaving something out of the notes does not delete it: keep the original material exactly as received, in the case file.
```

Everything above the line is the case record, ready for `counsel-flags`. If nothing was left out, say so in one line instead of the table. If the user asks for one part only (for example the chronology), return that part with the header.

## Good practice

- **Neutral wording:** describe, never characterise. Use roles and IDs, not "victim", "perpetrator", "accused" or "culprit"; "said" or "wrote", not "admitted", "confessed" or "claimed"; what was said or done, not "aggressive", "hysterical" or "toxic". Quotes from the people involved stay word for word and attributed; the note-writer's own view stays out.
- **Same standard for every party:** the same verbs, level of detail and treatment of opinions for each person, whatever their seniority, how articulate they are or who reported first. Watch for stereotyped labels ("emotional", "abrasive", "intimidating") applied differently by gender, age, ethnicity, disability or other protected characteristics. Use they/them unless a person's pronouns are given.
- **Fairness:** the person the concern is about should know the issues and have a chance to respond; the person who raised it should be kept informed. If someone needs adjustments to take part (an interpreter, extra time), record the request, not the reason, and flag it for HR.
- **Minimal data:** record only what is relevant to the issues raised. Keep health, sexual orientation, religion, ethnicity, union membership or other special-category information only if the case requires it (for example a discrimination allegation that turns on it), mark it sensitive and restrict access.
- **Disclosable by default:** write every line as if the people involved, a tribunal or a court will read it, because they may (for example after a data access request). No asides, jokes or private opinions.
- **Confidentiality:** share the notes only with those the procedure names, and store them in the company's restricted case records, not in personal notes or chat. If someone asks for anonymity, record the request and flag that full confidentiality may not be possible `[check local law / policy]`.
- **Records over time:** date every update and never rewrite earlier entries; add a dated correction instead.
- **Draft only:** this skill never contacts anyone, sends anything or makes a decision.

## Limits and escalation

- Grievance and disciplinary procedures, time limits, the right to be accompanied, suspension and other interim measures, whistleblower protection, data protection and employees' access to case records depend on jurisdiction. When the country is known, add one line: "Check the grievance, disciplinary, whistleblowing and data-access rules for [country/region] before acting on these notes." State no legal figures or conclusions; every legal point stays as `[check local law: …]`.
- Always recommend HR and an employment lawyer for any formal grievance, disciplinary matter or investigation, and before any interim measure, suspension or outcome.
- Urgent: any step 2 trigger means contacting HR and an employment lawyer now (emergency services or the police first if anyone is in danger). If a senior leader or the case owner is involved, the case needs an owner and investigator outside their line, possibly external. If a minor is involved, follow the safeguarding process and get specialist advice (reporting duties: `[check local law]`).
- Never draft findings, investigation conclusions, outcome, warning, disciplinary or dismissal letters, settlement terms or a reference about the matter. If asked, explain that these need HR and an employment lawyer, and offer to update the notes or run `counsel-flags` instead.
