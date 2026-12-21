---
name: visa-questions
description: Prepares the immigration side of a cross-border hire or move for a conversation with an immigration lawyer or provider, from the role, the person's situation and the destination, and returns the facts to gather, documents to collect, questions to ask, timing and dependency risks, and a consent and privacy note, never assessing whether anyone qualifies for a visa or permit. Use when the user asks about visas, work permits or sponsorship for a hire, or says things like "does our candidate need a work permit", "what should we ask the immigration lawyer", "prepare for sponsoring a visa" or "what information do we need for a work visa application". Not for the overall country hiring brief (location-brief) or briefing counsel on the whole international setup (counsel-brief).
metadata:
  department: international-hiring
---

# Visa questions

Prepare the immigration side of a cross-border hire or move for a conversation with an immigration lawyer or authorised provider: the facts, documents, questions, timing risks, and privacy and fairness notes, never an assessment of whether anyone qualifies.

## When to use

- The company wants to hire someone to work in a country where they may not already have permission to work, and needs to know what to ask before promising a start date.
- An existing employee is moving to another country (for example after `relocation-plan`) and the immigration side needs preparing.
- The user asks "does our candidate need a permit?" or "which visa should we use?": this skill says that only counsel can answer and prepares that conversation.
- A permit situation has changed (an expiring permit, a refusal, a change of role or salary) and the facts and questions for counsel are needed fast.

Not for: the overall country hiring brief and employing model (use `location-brief`), the ready-to-send brief to counsel on the whole international setup (`counsel-brief`), tracking cross-border blockers and the earliest start date (`start-dependencies`), planning the move itself (`relocation-plan`) or the in-country right-to-work check before day one (`offers-and-starts:start-checklist`).

## Inputs

Accept whatever the user has: the output of `location-brief` or `relocation-plan`, offer details (for example from `offers-and-starts:offer-packet`), pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Destination: the country, and region if relevant, where the person will live and work, and who will employ them there (own entity, employer of record, not decided yet).
2. The role as planned or offered: title, level, salary as given (with currency), hours, work location and pattern (on-site, hybrid, remote within the destination), intended start date and duration (permanent, fixed-term, temporary assignment).
3. The person's situation in general terms, only as far as they have shared it for this purpose: new hire or existing employee moving; current country of residence; whether they already hold permission to work in the destination (yes / no / not known); whether family members would move too. No document numbers or copies.
4. What prompted this and how urgent it is: a planned offer, an accepted offer, an internal move, or an existing permit issue (expiring, refused, a change of role, salary or employer), with any dates already set.

**Optional.** Use if given; otherwise leave a visible placeholder like `[sponsor status]`. Never invent pay, dates, names or immigration facts.

- Job description, salary breakdown and offer or contract terms already agreed.
- Employing entity details: legal name, registration in the destination, any earlier sponsorship or immigration filings, and sponsor status `[check whether the company can sponsor]`.
- The company's sponsorship policy, who pays fees and costs, and the budget.
- The immigration lawyer or provider already engaged, if any, and when advice is needed.
- Rules or sources the user already has (official government pages, earlier advice from counsel): used only as given, and cited.

If the user only wants a quick draft, proceed with `[destination]` and `[start date]` placeholders and say every question is provisional until they are known.

## Steps

1. **Gather and minimise.** Ask only for missing required items. Refer to the person by role or an ID (`C-01` for a candidate, `E-01` for an employee). Record nationality, immigration history or family details only if the person shared them for this purpose and counsel will need them; otherwise write `[to be shared by the person directly with counsel]`.
2. **Redirect eligibility questions.** If the user asks whether the person needs a visa or permit, which route applies or whether they qualify, say plainly that only an immigration lawyer or authorised provider for the destination can assess that, then prepare the conversation. Never answer with "probably", "usually" or "likely", and never rank routes or chances.
3. **Check for urgency first.** Put the urgent line at the top and keep the output to what counsel needs now when: someone may already be working without confirmed permission; a permit expires soon or has expired; an application was refused; a change of role, salary, hours, location or employer could affect an existing permit; or a minor's or family member's status is involved. Add "do not do yet" items: do not change the role, pay or location, set or announce a start date, let travel or work begin on an assumption, or end or change anyone's employment until counsel has advised.
4. **Apply the source rule.** Never state a country's immigration, employment or tax facts from memory: route or visa names, salary or skill thresholds, quotas, fees, processing times, required documents, sponsor duties or reporting deadlines. Each becomes a question for counsel or a `[verify: …]` placeholder. Use a fact only if the user provides it (label it "provided by user") or the environment can search official sources (label it with the source and date accessed, still to confirm with counsel).
5. **Summarise the situation** (output section 1) with only the facts given; anything missing stays a placeholder.
6. **List the facts to gather** (section 2). From the company: job description, salary and benefits as offered, entity details, sponsor status `[check whether the company can sponsor]`, who signs and who pays. From the person: only with their consent, only what counsel asks for, through a secure channel (the provider's portal, an encrypted form, or directly with counsel), never by plain email or chat.
7. **Turn documents into questions** (section 3). Ask counsel which documents they will need, from whom and in what form. Name generic categories only (identity, qualifications and experience, current status, company and role documents, translations or certification) and mark the list "to confirm with counsel, not definitive".
8. **Write the questions for counsel or provider** (section 4) in priority order, each tagged High, Medium or Low. Cover at least: which routes might apply and what decides eligibility; employer obligations, sponsor steps and costs, and which costs the company may or must pay; processing time and what speeds it up or slows it down; whether the person can work in the meantime, including remotely from where they are now; family members; start-date implications; renewal, change-of-job, salary-change and travel rules; what happens if the application is refused; and the company's record-keeping and reporting duties. Add questions specific to the facts given.
9. **Map timing and dependency risks** (section 5): each dependency, why it could move the start date, its owner and the question that settles it. Never estimate processing times: the earliest start stays `[after permission is confirmed + time counsel advises]`. Mark items to carry into `start-dependencies`, and tax, payroll or permanent establishment points (for example remote work before the move) for `counsel-brief`.
10. **Add the consent and privacy note** (section 6) and the **fairness note** (section 7) from Good practice, applied to this case.
11. **Close.** Recommend an immigration lawyer or authorised provider for the destination. Offer `counsel-brief` to turn this into a ready-to-send brief, and `start-dependencies` to track the blockers and the earliest start date.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Include the urgent line only when step 3 applies.

```markdown
> **Urgent — contact an immigration lawyer or authorised provider today:** [trigger, for example permit expires on date]. Do not [next step] until you have advice.

## Visa questions: [Role title] · [destination country, region] · [date]

**Not an eligibility assessment.** Only an immigration lawyer or authorised provider for [destination] can say whether [C-01] needs a visa or permit, which route might apply or whether they qualify.
**Jurisdiction:** immigration rules depend on the country and change often; every country fact here is a question to verify.

### 1. Situation summary
| Item | As given |
|---|---|
| Role and level | [title, level] · [full-time / part-time] |
| Salary | [amount, currency, as given] |
| Destination and work location | [country, region] · [on-site / hybrid / remote] |
| Employer in destination | [own entity / employer of record / not decided] |
| Intended start and duration | [date] · [permanent / fixed-term / assignment: length] |
| Person | [C-01 / E-01] · [new hire / internal move] · currently resident in [country] |
| Holds permission to work in destination | [yes / no / not known], as shared by the person |
| Family members moving | [yes / no / not known] |
| Trigger and deadlines | [planned offer / accepted offer / move / permit issue] · [dates] |

### 2. Facts to gather
**From the company** (owner: [role]): [job description · salary and benefits as offered · entity details · sponsor status: [check whether the company can sponsor] · who signs and who pays]
**From the person** (only with consent, via [secure channel], only what counsel requests): [items counsel asks for, or "wait for counsel's list"]

### 3. Documents to confirm with counsel (not a definitive list)
- [ ] Which documents will you need from the company, and in what form?
- [ ] Which documents will you need from the person, and do any need translation or certification?
- [ ] [question specific to this case]

### 4. Questions for counsel or provider
1. **[Topic] · [High / Medium / Low]:** [question]
2. [...]

### 5. Timing and dependency risks
| Dependency or risk | Why it could move the start date | Owner | Question that settles it | Carry to |
|---|---|---|---|---|
| [item] | [reason] | [role] | [question] | [start-dependencies / counsel-brief] |

**Earliest start:** [after permission is confirmed + time counsel advises] · **Do not do yet:** [steps, or "none"]

### 6. Consent and privacy
[What the person agreed to share and for what purpose · secure channel · who can see it · where it is stored · retention: [ask counsel about record-keeping duties]]

### 7. Fairness
[Sponsorship decision for this role and its reason · applied the same way to every candidate · question for counsel on when the company may ask about permission to work]

**Sources:** [provided by user / searched: source and date accessed / none: every country fact is a question above]
**Placeholders to fill:** [list every placeholder left, or "none"]

**Next step:** take these questions to an immigration lawyer or authorised provider for [destination] before promising a start date; then use `counsel-brief` and `start-dependencies`.
```

## Good practice

- **Wording:** "ask counsel whether…", "might apply". Never "you need", "you qualify", "use this visa" or "this takes X weeks".
- **Inclusive language:** "international hire", "person relocating", "without confirmed permission to work". Never "alien", "illegal" or "foreign worker"; use a name only when one is needed, and the one the person gave.
- **Fairness and bias check:** treat candidates the same whatever their nationality, name, accent or assumed immigration status, beyond what the law requires. Decide whether a role can be sponsored before shortlisting, record why, and apply it to everyone. Never assume someone needs, or does not need, a permit from their name or origin. Some countries restrict asking about immigration status or nationality during hiring: ask counsel when and how the company may ask, then ask every candidate the same question at the same stage.
- **Privacy:** nationality, immigration status and history, and family details are highly sensitive. Collect only what counsel requests, with the person's consent; prefer that they share documents directly with counsel or the provider; limit access to HR and counsel (the hiring manager needs only timing implications); store securely; keep only as long as counsel advises. Never ask the person to paste documents or numbers into chat or email.
- **Honesty:** never invent pay, dates, names or immigration facts; a labelled placeholder or question beats a confident guess.

## Limits and escalation

- Immigration rules depend on the destination and often on the person's nationality and history, so every item is provisional; give no legal conclusions.
- Always recommend an immigration lawyer or authorised provider for the destination; in some countries only regulated advisers may give immigration advice: `[check who may advise in destination]`. Counsel instructed by the company acts for the company, so the person may want independent advice too.
- Use the urgent line, and contact counsel at once, when someone may already be working without confirmed permission, a permit is expiring, an application was refused, a change of role or salary could affect an existing permit, or a minor's or family member's status is involved.
- Employment, tax, social security and permanent establishment questions go to `counsel-brief`; the choice of employing model goes to `location-brief`.
- This skill does not assess eligibility, choose a route, fill in forms, draft submissions to authorities or advise the person directly.
