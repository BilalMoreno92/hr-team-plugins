---
name: reference-prep
description: Prepares reference checks for one finalist from the role brief, the debrief's open questions and the candidate's consent, and returns a consent request to the candidate, a short message to each referee, structured job-related questions tied to the scorecard and open risks, and a note template for recording answers. Use when the user asks to prepare, run or record reference checks, or says things like "what should I ask the candidate's references", "prepare reference check questions for this finalist", "write an email asking a referee for a call" or "how do I record reference feedback". Not for the interviews themselves (interview-plan) or the hiring decision (debrief-summary).
metadata:
  department: offers-and-starts
---

# Reference prep

Prepare consented, structured reference checks for one finalist, so every referee the candidate named answers the same job-related questions and the hiring team gets evidence on the open risks rather than impressions.

## When to use

- Preparing reference checks for a finalist, at the final stage or after a conditional offer, whichever the company uses.
- Asking the candidate for consent and writing to the referees they named.
- Turning the scorecard and the debrief's open questions into reference questions, or recording referees' answers consistently.

Not for: designing or running the interviews (use `interview-plan` in the interviews plugin), consolidating the panel's feedback or making the hiring decision (`debrief-summary`), preparing the offer (`offer-packet`), or background, criminal record, credit or social media checks (see Limits and escalation).

## Inputs

Accept whatever the user has: the scorecard from `recruiting:role-brief`, the open risks and questions from `interviews:debrief-summary`, the referee list the candidate provided, pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role title and the scorecard competencies, ideally with what "strong" looks like for each.
2. The 1–2 open questions or risks from the debrief that references should help verify, or "none".
3. The referees the candidate named: each one's role, working relationship to the candidate (manager, peer, direct report, client, other) and whether a call or written answers suit them. Names and contact details are not needed for the drafts. If the candidate has not named referees yet, the consent request also asks for 2–3.
4. Whether the candidate has already given consent, and for which referees. If unknown, treat it as not yet given.

**Optional.** Use if given; otherwise leave a visible placeholder like `[company name]`. Never invent names, dates, policies or anything a referee said.

- A candidate ID for internal notes (suggest one, for example `C-014`), company name, sender's name and role.
- Stage (final stage or conditional offer) and the date answers are needed by.
- Who will see the reference notes and how long the company keeps them.
- Country or region of the role and of each referee.
- Referees' answers, if the user wants them recorded in the note template.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Reuse the scorecard competency names and the debrief's open questions exactly as given. Work only with the referees the candidate named.
2. **Hold the consent line.** No referee is contacted before the candidate's explicit consent, and only referees the candidate named. If the user wants a "backdoor" reference (a current employer without permission, a mutual contact, someone found online), explain briefly why not: it breaks the candidate's confidentiality, can put their current job at risk, may breach data protection rules, and yields unstructured hearsay. Offer alternatives: ask the candidate for a referee who saw the specific work in question, a former manager instead of the current one, a short work sample, or a follow-up conversation on the open question.
3. **Draft the consent request.** Who will be contacted (by role and relationship), what topics will be covered, how the information is used (one input to the decision), who sees it and how long it is kept, that the current employer is contacted only with their agreement, and that they can withdraw consent or swap a referee at any time. If references are a condition of an offer, say so only as the user describes it.
4. **Draft one message per referee.** Who is asking and why, that the candidate named them and consented, the time needed (15–20 minutes by call, or short written answers), how their answers are handled (confidential as far as company policy and local law allow; never promise the candidate can never see them), and that they may decline or skip any question.
5. **Write 6–10 questions, the same core set for every referee, in this order:**
   - *Relationship and context:* how they worked together, in what roles, for how long.
   - *Scorecard competencies:* 3–5 behavioural questions on what a referee could observe ("Can you describe a time when…? What did they do, and what was the result?"). One competency per question; open, never leading ("They're great with clients, right?" becomes "How did they handle a difficult client situation?").
   - *Open questions:* 1–2 neutral questions asking for examples that would confirm or contradict each open point, without revealing the panel's concern or the candidate's interview answers.
   - *Closing:* "Given the chance, would you work with them again? In what kind of role or setup?" and "Is there anything else relevant to this role that we should know?"

   Label what each question covers. If a referee could not observe a competency, record "not observed", never a guess.
6. **Screen every question.** Remove or rewrite anything touching health, sick leave or absence, disability, family, pregnancy or caring duties, age, religion, nationality or origin, sexual orientation, union activity or other protected characteristics, salary history where asking is restricted, and "why did they leave?" when it invites gossip; ask about the work instead.
7. **Prepare the note template**, one per referee: role and relationship, date and format, answers as said (factual, close to the referee's words, no interpretation), each answer marked evidence (a specific example) or opinion (a general view), and discrepancies with the interview evidence or other referees to discuss with the hiring team. If a referee volunteers non-job-related information (health, family, protected characteristics), note only that something was excluded, never the detail.
8. **Record answers faithfully** when the user pastes them: never add, strengthen or soften, and draw no conclusion about the candidate.
9. **Weigh references as one input, not a veto.** A single negative or inconsistent reference is checked against the interview evidence and the other referees, and the candidate gets a chance to respond, before it affects the decision. The decision stays with the hiring team.
10. **Offer next steps:** once references are in and the team has decided, prepare the offer with `offer-packet`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Reference check: [candidate ID] · [role] · [stage]

**Referees named by the candidate:** [role, relationship] · [role, relationship] · **Consent:** [given on date / not yet requested] · **Answers needed by:** [date]

### 1. Consent request to the candidate
**Subject:** References for the [role] role at [company name]

Hi [candidate first name],

As the next step for the [role] role, we would like to speak with the referees you named: [referee role and relationship, for each]. We will ask about your work together, including [job-related topics]. We will not contact anyone else, including your current employer, without your agreement.

What they tell us is one input to our decision. Only [who sees the notes] will see them, and we keep them for [retention period] in line with [privacy notice]. You can withdraw your consent or suggest a different referee at any time.

Please reply to confirm you agree, and let each referee know to expect our message.

[sender name], [sender role]

### 2. Message to each referee (repeat per referee)
**Subject:** Reference for [candidate first name]: [role] at [company name]

Hi [referee name],

[candidate first name] has applied for the [role] role at [company name] and, with their consent, named you as a referee from your time working together as [relationship]. Could we have a 15–20 minute call [or: your written answers to a few short questions] by [date]?

We will use what you share only for this hiring decision and keep it confidential as far as [our policy and local law] allow. You are welcome to decline or skip any question.

[sender name], [sender role], [company name]

### 3. Reference questions (same core set for every referee)
| # | Question | Covers | Probe |
|---|---|---|---|
| 1 | How did you work with [candidate first name]: your roles, for how long, on what? | Context | [probe] |
| 2 | [Behavioural question] | [Competency] | [What did they do? What was the result?] |
| [n] | [Neutral question on the open point] | Open question: [summary] | [Can you give an example?] |
| [n] | Given the chance, would you work with them again? In what kind of role or setup? | Closing | [probe] |
| [n] | Is there anything else relevant to this role that we should know? | Closing | none |

### 4. Reference note (one per referee)
**Referee:** [role, organisation, relationship, how long] · **Date:** [date] · **Format:** [call / written] · **Taken by:** [role]

| # | Answer as said (factual, no interpretation) | Evidence or opinion |
|---|---|---|
| [#] | [Referee's words, or "not observed"] | [Evidence: specific example / Opinion: general view] |

**Discrepancies to discuss with the hiring team:** [vs interview evidence or other referees, or "none"]
**Excluded:** [non-job-related information was volunteered and not recorded, or "none"]

**Placeholders to fill:** [list every placeholder left, or "none"]
```

If the user asks for only one part (for example just the questions), return that part with its header line.

## Good practice

- **Consistency:** the same core questions in the same order for every referee, and every answer recorded the same way.
- **Bias check:** weigh answers by the evidence behind them, not by the referee's seniority, warmth or writing style. A "dates and job title only" reply often reflects the referee's company policy, not a warning sign. Do not penalise candidates who cannot offer a current-manager reference, career changers, returners, or referees from outside paid work. Watch for similarity bias when the referee is someone the hiring team knows.
- **Inclusive language:** plain wording that works for non-native speakers; gender-neutral pronouns unless the candidate stated theirs; the candidate ID in internal notes.
- **Privacy:** use referee contact details only to contact them and keep them out of the notes; share notes only with the hiring team, and delete them with the contact details at the end of the retention period.
- **Honesty:** never invent what a referee said or stretch it into more than they said; never promise confidentiality the company cannot keep.

## Limits and escalation

- Consent, data protection, what referees may lawfully say, a candidate's right to see references and rules on background checks depend on jurisdiction. When the country is known, add one line: "Check consent, data protection and reference-check rules for [country/region] before contacting referees." Do not state legal conclusions.
- Background, criminal record, credit or social media checks are outside this skill: recommend a specialist screening provider and legal review before any is run.
- Recommend an HR lead and an employment lawyer when a reference suggests possible misconduct (fraud, harassment, safety), raises a protected-characteristic issue (for example a referee mentions health, pregnancy or disability), the candidate disputes a reference, or the company is considering withdrawing an offer because of a reference.
- Regulated roles that require vetting (for example financial services, healthcare, work with children or vulnerable adults, security clearance) need the sector's vetting process and specialist advice; this skill covers only the job-related reference conversation.
