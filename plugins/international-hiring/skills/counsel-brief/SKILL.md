---
name: counsel-brief
description: Prepares a brief for an immigration or international employment lawyer from the location brief, visa questions, relocation plan or notes, and returns the context in one page, the facts and documents, the decisions the company must make, prioritised questions, deadlines and what counsel is asked to deliver, ready to send. Use when the user asks to brief or instruct a lawyer or provider on an international hire, relocation or expansion, or says things like "brief our lawyer on hiring in Spain", "write instructions for our immigration counsel", "prepare a pack for the employment lawyer abroad" or "what should we send counsel before the call". Not for listing legal risks in a domestic policy or case (counsel-flags) or the visa-specific questions alone (visa-questions).
metadata:
  department: international-hiring
---

# Counsel brief

Turn the work done on one international hire, relocation or expansion into a single ready-to-send brief for immigration or international employment counsel, so a company without in-house legal gets clear answers to the questions that matter most, in time.

## When to use

- Outputs of `location-brief`, `visa-questions`, `relocation-plan` or `start-dependencies` (or notes) now need to go to one lawyer or provider in one message.
- The company is about to instruct immigration, international employment or cross-border tax counsel, an employer of record (EOR) or a relocation provider, and wants facts, decisions and questions ready before the first call.
- `policy-handbook:counsel-flags` sent cross-border points here.

Not for: listing legal risks in a domestic policy or case (use `policy-handbook:counsel-flags`), preparing only the visa or permit facts and questions (`visa-questions`), comparing hiring options for a country (`location-brief`), tracking start blockers (`start-dependencies`) or planning the move (`relocation-plan`).

## Inputs

Accept whatever the user has: outputs of `location-brief`, `visa-questions`, `relocation-plan` or `start-dependencies`, the cross-border points from `counsel-flags`, an email thread, pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The matter: hire, relocation or expansion; the role (title only); the country of work, and city or region if known; where it stands (for example candidate chosen, offer made, move agreed).
2. Who we are: the company's home country and headcount, and any entity, EOR, payroll provider or contractors already in the target country, or "none".
3. Fixed dates: target start or move date, offer expiry, expiry of the person's current permit or visa, any other deadline, or "none yet".
4. What you want from counsel and by when (written advice, a call, document review, a fee estimate, a timeline) and, if a specific person is involved, whether they have agreed to their details being shared with counsel.

**Optional.** Use if given; otherwise leave a visible placeholder like `[counsel or firm]`. Never invent facts, dates, deadlines, law firm names, fees or legal rules.

- Decisions already made and still open: EOR or own entity, sponsorship, employee or contractor, contract terms, start date, relocation support, equity.
- Documents available: job description, draft offer, current contract, org chart, the person's documents (listed, never pasted).
- Counsel or firm, sender name and role, the secure channel for documents, any budget or fee arrangement.
- Rules or sources the user already has (earlier advice, official guidance): used only as given, and cited.

If the user wants a quick draft, proceed with placeholders and mark every fact "to confirm".

## Steps

1. **Gather and scope.** One brief per matter: if several people, countries or moves are mixed, ask which one this brief covers and offer one brief each. Ask only for missing required items. Refer to the person by role and ID (`C-01` for a candidate, `E-01` for an employee); use a name only if counsel needs it.
2. **Check for urgency first.** Put the urgent line at the top and keep the brief short and focused when: someone already works, or is about to start, in a country without confirmed permission to work or a compliant employment setup (entity or EOR, payroll, contract); a permit, offer or start deadline is so close that advice may not arrive in time; or the country, a party or a payment route may be subject to sanctions or export restrictions. Never suggest the person keeps working, travels or starts before counsel answers.
3. **Separate facts from assumptions.** Each fact gets a source (user, an upstream skill, a document, a cited search result) and a status: confirmed or to confirm. Any statement about the country's employment, tax, social security or immigration rules that the user did not provide, or that has no cited source, becomes a question, not a fact. A search result keeps its title and date and stays "to confirm with counsel".
4. **List the decisions.** Decided: what, who and when, as given. To decide: for example EOR or own entity, sponsorship, employee or contractor, contract terms, start date, relocation support. Link each open decision to the questions that unblock it. Never choose for the company.
5. **Merge and prioritise the questions.** Collect questions from every input, merge duplicates keeping each source tag (LB, VQ, RP, SD, CF, notes) and group them by area: employment law; tax, social security and permanent establishment; immigration; data protection; contractor status; equity and benefits. Add a question only where the facts trigger a gap. Priority with a reason: **High**, it blocks a decision, a date or someone's right to work, or is hard to undo; **Medium**, it affects cost, terms or design but can follow the first answers; **Low**, later phases or good practice. Keep about 12 questions in the brief and move the rest to "Later questions".
6. **Set deadlines and the ask.** Dates only as given, with their source. Work back an "advice needed by" date from the earliest deadline only if the user gave counsel's turnaround; otherwise `[advice needed by]`. List what counsel should deliver and by when, including a fee estimate before work starts.
7. **Check personal data.** Keep only what counsel needs. Passport and permit details, dates of birth, immigration history, family members, health and pay go as attachments via the secure channel, never in the email body. Record consent, or "to obtain" before anything personal is sent.
8. **Draft the covering email:** short, factual, marked confidential, top 3 questions, attachments, deadline and how personal documents will be sent.
9. **Close.** List every placeholder and recommend the right specialists. When answers arrive, offer `start-dependencies` to update blockers and the earliest start date, and `relocation-plan` or `location-brief` if the answers change the plan.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Include the urgent line only when step 2 applies.

```markdown
> **Urgent — contact counsel now:** [trigger, for example E-01's permit expires on date]. Do not [start / travel / sign / pay] until you have advice.

**Subject:** Confidential: request for advice: [hire / relocation / expansion], [role or ID], [country]
**CONFIDENTIAL. Prepared to seek legal advice from [counsel or firm].** Privilege rules vary by country: ask counsel how to label, store and share this brief.

## Counsel brief: [matter] · [country of work] · [date]

**Jurisdiction:** This may involve the law of [home country], [country of work] and [other countries]; everything below is facts and questions, not legal conclusions.

### 1. Who we are
[Company], based in [home country], [headcount] people. In [country of work]: [entity / EOR / payroll provider / contractors / none], as given.

### 2. The matter
[3–5 sentences: hire, relocation or expansion; role; country and city; where it stands; target dates.]

### 3. Facts and documents
| # | Fact | Source | Status |
|---|---|---|---|
| F1 | [fact] | [user / skill / document / cited source and date] | [Confirmed / To confirm] |

| Document | Attached or on request | Personal data? |
|---|---|---|
| [document] | [attached / on request] | [yes: via secure channel / no] |

### 4. Decisions
**Already decided:** [decision, who, when] or "none yet".

| Still to decide | Options we are considering | Unblocked by |
|---|---|---|
| [decision] | [options as given] | [Q#] |

### 5. Questions for counsel
| # | Priority and why | Area | Question | Source |
|---|---|---|---|---|
| Q1 | [High: blocks start date] | [area] | [Please confirm whether / what / how …] | [VQ, SD] |

**Later questions:** [list, or "none"]

### 6. Deadlines and constraints
| Date | What | Source | Status |
|---|---|---|---|
| [date] | [offer expiry / start date / permit expiry / other] | [source] | [Confirmed / To confirm] |

### 7. What we ask counsel to deliver
- [ ] [Written advice on Q1–Q#] by [date]
- [ ] [Call / document review] by [date]
- [ ] Fee estimate and engagement terms before work starts
- [ ] Expected timeline for [permit / setup / move]

### 8. Contact and logistics
**Contact:** [name, role, email] · **Decision-maker:** [role] · **Secure channel for personal documents:** [channel] · **Consent:** [ID agreed on date / to obtain]

### Covering email
Hi [counsel name],

We would like your advice on [one-line matter] in [country]. [Where it stands and the key date.] The attached brief sets out the facts, our open decisions and our questions. Our most urgent questions:
1. [Q1]
2. [Q2]
3. [Q3]

Attached: [brief, documents]. Personal documents for [ID] will follow via [secure channel]. Could you send [deliverables] by [date], with a fee estimate before you start?

[sender name], [sender role]

**Placeholders to fill:** [list, or "none"] · **Personal data check:** [what is included and why; what goes separately]
**Next step:** when counsel answers, update `start-dependencies` with the new blockers and earliest start date.
```

## Good practice

- **Questions, not conclusions:** "Please confirm whether…", "What would we need to…". Never "allowed", "legal", "compliant" or "qualifies", and never thresholds, minimum salaries, processing times, notice periods, tax rates or social security rules from memory.
- **Inclusive language:** gender-neutral wording; "partner" and "family members" without assumptions about who they are; describe the person by role and the facts that matter.
- **Bias check:** nationality, immigration status, age, family situation or sponsorship need appear only where a question requires them. If notes suggest preferring or rejecting someone on those grounds, keep it out of the brief and flag it to the user as a point to raise with counsel.
- **Privacy:** IDs instead of names, minimum data, secure channel, consent noted; share the brief only with counsel and the people who need it, and ask counsel how long to keep it.
- **One page:** context first, high-priority questions first; counsel can ask for more.

## Limits and escalation

- Cross-border work involves the law of at least two countries (employment, tax, social security, permanent establishment, immigration, data protection) plus contracts: this brief frames questions and never states the law or a conclusion.
- Someone working without permission or a compliant setup, an imminent deadline, or a possible sanctions or restricted-country link always gets the urgent line at the top; for sanctions, involve a sanctions or export-control specialist before any offer, contract or payment.
- Match the adviser to the question: an immigration lawyer for permits and status, an international employment lawyer for contracts, EOR or entity and contractor status, a tax adviser for tax, social security, permanent establishment and equity, a data protection specialist for international transfers. An EOR or relocation provider can explain its own service; independent advice covers the company's own risks.
- This skill does not assess visa eligibility, give advice, draft contracts or offer letters, choose counsel, estimate fees or make the decision.
- If the person may lose their status or is in distress, point first to the support the company really offers and to counsel urgently.
