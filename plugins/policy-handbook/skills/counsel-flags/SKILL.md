---
name: counsel-flags
description: Reviews a draft policy, handbook change or employee relations case and lists the legal and risk points to raise with an employment lawyer, and returns flags by risk area with why each matters, the facts counsel will need and the questions to ask, prioritised, without giving legal conclusions. Use when the user asks what could go wrong legally, what to check with a lawyer or how risky a policy or case is, or says things like "what should our lawyer look at in this policy", "flag the legal risks in this draft", "is there anything risky in how we handled this case" or "prepare questions for our employment lawyer". Not for immigration or cross-border questions (counsel-brief) or writing case notes (case-notes).
metadata:
  department: policy-handbook
---

# Counsel flags

Spot the legal and risk points in a draft policy, handbook change or employee relations case and turn them into a prioritised, confidential brief for an employment lawyer: issue-spotting for founders, managers and HR, never legal advice.

## When to use

- A new policy (for example from `policy-draft`) or a handbook change (from `handbook-update`) needs a risk check before it goes to a lawyer or is announced.
- An employee relations case (a grievance, conduct concern, investigation or planned dismissal, ideally summarised with `case-notes`) needs a check of what could go wrong and what to ask counsel.
- The user wants the questions, facts and documents ready before a call with an employment lawyer.

Not for: immigration, work permits or cross-border employment questions (use `counsel-brief` in the international-hiring plugin), writing or tidying case notes (`case-notes`), drafting a new policy (`policy-draft`) or applying counsel's answers to the handbook (`handbook-update`).

## Inputs

Accept whatever the user has: the output of `policy-draft`, `handbook-update` or `case-notes`, any policy text, a before-and-after of a handbook section, a case summary, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The material to review: the policy or handbook text (with what changed, for a handbook change), or the case facts in date order. For a case, facts only; opinions and conclusions are not needed.
2. Where the people affected work: every country, and the state, province or region where rules may differ within a country.
3. Status and next step: for a policy, whether it is a draft, approved, announced or in force, and the planned announcement or effective date; for a case, its current stage and the action being considered (for example an investigation meeting, a warning, a dismissal or a settlement), with any dates already set.
4. Anything already escalated, or "none": a formal grievance, a complaint to a regulator or labour inspectorate, a tribunal or court claim, a lawyer's letter, a whistleblowing report or a safety incident.

**Optional.** Use if given; otherwise leave a visible placeholder like `[headcount in country]`. Never invent facts, dates, policy wording or legal rules.

- Headcount overall and per country, employee representatives (union, works council, staff forum) and any collective agreement.
- Who the policy or case covers: employees, part-time or fixed-term staff, contractors, interns, people on leave.
- Related policies, handbook sections, contracts or offer letters the text touches, for the consistency check.
- How similar cases, or earlier versions of the policy, were handled.
- Legal sources the user already has (a statute, official guidance, earlier advice from counsel): used only as given, never added from memory.
- The lawyer or firm, who sends the covering note, and when advice is needed.

If the user wants a quick first pass, proceed with `[country]` and `[stage]` placeholders and say every flag is provisional until they are known.

## Steps

1. **Gather and pick the mode.** Policy mode for a new policy or a handbook change; case mode for an employee relations case. Ask only for missing required items. Replace names with IDs (`E-01`, `M-01`) unless a name is essential.
2. **Check for urgency first.** If a dismissal or disciplinary outcome is planned within days, a tribunal or court claim or lawyer's letter is active, a regulator or inspectorate has made contact, a whistleblowing disclosure was made, or someone's health or safety is at risk, put the urgent line at the top and keep the review short and focused on what counsel needs now. For a safety risk, the company's safety procedure or emergency services come before any paperwork.
3. **Split off cross-border points.** Immigration status, work permits, people working from a country other than their employer's, or relocation: list them once as points for `international-hiring:counsel-brief` and do not analyse them here.
4. **Run the risk-area checklist.** Go through every area below. Raise a flag only where something in the text or the facts triggers it, and quote or reference it (clause number, section heading, chronology date). Include silences that matter, for example a monitoring rule that says nothing about what data is kept. List the areas without a flag in one line.
   - **Discrimination and equal treatment:** rules, criteria or outcomes that treat people differently, or could fall harder on a group with a protected characteristic (indirect discrimination), such as full-time-only perks or rules tied to age, availability or location.
   - **Reasonable adjustments or accommodation:** rules with no route for disability, health, religion or caring needs.
   - **Pay and working time:** deductions, overtime, on-call, travel time, hours and breaks, expenses, clawbacks.
   - **Leave and family rights:** sick, parental, carer's or other leave, and anything that could penalise someone for taking it.
   - **Contract terms and changes:** whether a rule changes existing terms, may need consent, consultation or notice, or is described as contractual or discretionary.
   - **Dismissal and discipline procedure:** clear standards, notice of allegations, a chance to respond, impartiality, appeal, consistency with past cases.
   - **Whistleblowing and retaliation:** any link between a complaint, a disclosure or the use of a right and a later adverse step.
   - **Harassment:** definitions, reporting routes, protection for people who report, harassment by clients or other third parties.
   - **Data protection and monitoring:** what is collected, monitored or kept, why, for how long, who sees it, sensitive data.
   - **Health and safety:** hazards, remote or lone work, wellbeing, incident reporting.
   - **Collective rights:** employee representatives, union activity, information and consultation duties.
   - **Immigration status:** only to redirect (step 3).
   - **Contractor status:** contractors managed like employees, or employee policies applied to them.
   - **Record keeping:** what is written, by whom and where it is stored, and opinions or conclusions recorded as fact.
   - **Consistency:** conflicts with other policies, the handbook, contracts, offer letters or past practice.
5. **In case mode, stay on facts and procedure.** Work only from the facts given; never judge credibility, guilt or who is right. Flag procedural fairness (was the person told what is alleged, given a chance to respond and to be accompanied where that applies, heard by someone impartial), timing (a step that follows closely after a complaint, leave, a health disclosure or a pregnancy announcement), consistency with similar cases, and deadlines that may already be running: `[check local law: time limits]`. If the notes mix opinion with fact, flag it under record keeping and suggest `case-notes`.
6. **Prioritise, with a reason for each.** High: an action is imminent or hard to undo, a protected characteristic or protected activity is involved, or a claim or regulator is already involved. Medium: a real risk that can still be fixed before the policy goes live or the case moves on. Low: wording, clarity or good practice. Pick the top 3 for the summary.
7. **List the information gaps:** facts that could change a flag or its priority, and who can supply them.
8. **Write "do not do yet"** only for relevant steps that are hard to undo before advice: announcing the policy, changing contracts, pay or hours, holding a dismissal or disciplinary meeting, sending an outcome letter, editing or deleting records, revealing who raised a concern.
9. **Draft the covering note to counsel:** short, factual, marked confidential, with the questions in priority order, the documents attached and the date advice is needed.
10. **Close.** Recommend an employment lawyer for the jurisdiction. Offer `handbook-update` to apply counsel's answers, and `case-notes` if the case facts need restating first.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Include the urgent line only when step 2 applies.

```markdown
> **Urgent — contact counsel now:** [trigger, for example dismissal meeting planned for date]. Do not [next step] until you have advice.

**CONFIDENTIAL. Prepared to seek advice from [employment lawyer or firm].** Communications with counsel may be privileged depending on the jurisdiction: ask counsel how to label, store and share this document.

## Counsel flags: [policy name or case ID] · [country, state or region] · [date]

**Reviewed:** [document and version, or case notes dated] · **Mode:** [policy / handbook change / case] · **Status:** [draft / announced / in force / case stage and next step]
**Jurisdiction:** These points depend on the law of [country, state or region], on contracts and on any collective agreement; they are questions for counsel, not legal conclusions.

### 1. Top 3 flags
1. **[Area] · [High / Medium / Low]:** [what triggers it and why it may matter, in one line]
2. [...]
3. [...]

### 2. Flags by risk area
| # | Area | Trigger (quoted or referenced) | Why it may matter | Priority and reason | Facts and documents counsel will need | Questions for counsel |
|---|---|---|---|---|---|---|
| 1 | [area] | "[quote]" ([clause or date]) | [could affect … / may expose the company to …] | [High: reason] | [documents, dates, numbers] | Ask counsel whether [...] |

**Areas checked with no flag:** [list] · **For `international-hiring:counsel-brief`:** [cross-border points, or "none"]

### 3. Information gaps
| Missing fact | Why it could change the risk | Who can provide it |
|---|---|---|
| [fact] | [flag # and how] | [role] |

### 4. Do not do yet
- [ ] Do not [step] before counsel has answered flags [#, #].

### 5. Covering note to counsel
**Subject:** Confidential: request for advice on [policy name or case ID]

Hi [lawyer name],

We would like your advice on [one-line description] for staff in [country, state or region]. [Status and next step, with dates.] We have not [announced it / taken a decision / taken further action] yet.

Our main questions, in priority order:
1. [Question from the top flag]
2. [...]
3. [...]

Attached: [policy draft / handbook before-and-after / case chronology / contracts / related policies]. We need your view by [date] because [reason].

[sender name], [sender role]

**Placeholders to fill:** [list every placeholder left, or "none"]

**Next step:** have an employment lawyer qualified in [country, state or region] review these flags before you act.
```

## Good practice

- **Wording:** "may", "could", "ask counsel whether…". Never "this is illegal", "legal", "compliant" or "safe", and never a statutory minimum, figure, deadline or legal test from memory: use `[check local law: …]`. Cite a statute, guidance or case only if the user supplied it, and say so.
- **Neutrality in cases:** describe what happened and what was done, not who is believable; never label anyone a victim, perpetrator, troublemaker or liar.
- **Bias check:** look for rules or decisions that could fall harder on women, older or younger staff, disabled people, people with caring duties, part-time staff, people of a particular ethnicity, religion or nationality, or people who recently complained, and for inconsistent treatment of similar cases. Flag gendered or exclusionary wording in the policy itself.
- **Privacy:** IDs instead of names; describe health, disability, pregnancy or other sensitive facts only as far as a flag needs ("E-02 disclosed a health condition on [date]"), never diagnoses or detail; share the document only with counsel and the people who need it.
- **Proportion:** flag what the text or facts trigger, not every theoretical risk; a long list of low flags hides the high ones.

## Limits and escalation

- Employment law depends on the country, often the state or region, contracts and collective agreements, so every flag is provisional until the jurisdiction is known. Never give a legal conclusion; if the user asks "is this legal?", turn it into a question for counsel.
- Always end by recommending an employment lawyer: this list prepares the conversation and does not replace it.
- Imminent dismissal, active litigation or a tribunal claim, regulator contact, whistleblowing or a safety risk always get the "Urgent — contact counsel now" line at the top.
- Immigration and cross-border questions go to `international-hiring:counsel-brief`.
- This skill does not draft legal advice, dismissal or outcome letters, settlement terms or replies to a claim, and does not decide whether to proceed.
- If someone may be at risk of harm or in distress, point first to the company's safety procedure, emergency services or support the company really offers.
