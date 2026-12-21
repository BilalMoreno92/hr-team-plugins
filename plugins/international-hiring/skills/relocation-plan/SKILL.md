---
name: relocation-plan
description: Plans the move of an employee or new hire to another city or country from the move details and the company's relocation support, and returns a relocation timeline, a checklist of immigration, housing, tax, payroll, benefits and family steps with owners, the support package as the company defines it, costs as given, and the questions to check with specialists, without stating country rules from memory. Use when the user asks to plan or support a relocation, or says things like "plan the relocation of our engineer to Berlin", "what support should we offer someone moving countries", "build a relocation checklist" or "help me organise an employee's move abroad". Not for deciding whether or how to hire in a new country (location-brief) or the visa questions for a lawyer (visa-questions).
metadata:
  department: international-hiring
---

# Relocation plan

Turn one person's move to another city or country into a plan that HR, the manager and the employee can follow: a timeline, a checklist with owners, the company's support package, the known costs and the questions only specialists can answer.

## When to use

- An existing employee is moving to another city or country for the company, at the company's or their own request.
- A new hire has to relocate to take the job.
- The company wants to apply its relocation policy or budget to one move, or has none and needs to decide what to offer.
- Dates, permits or the employing entity changed and the plan needs updating.

Not for: deciding whether or how to hire in a new country, such as an employer of record, an own entity or a contractor (use `location-brief`), the facts, documents and questions for an immigration lawyer or provider (`visa-questions`), the brief to send to counsel (`counsel-brief`), cross-border start blockers and the earliest start date (`start-dependencies`), the offer itself (`offer-packet` in the offers-and-starts plugin), a cost budget across several hires (`budget-note` in the workforce-planning plugin) or the first-week agenda at the new location (`first-week` in the onboarding plugin).

## Inputs

Accept whatever the user has: a `location-brief`, the company's relocation policy, an `offer-packet` summary (offers-and-starts plugin), pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Who is moving and where: role (a title is enough; no name needed), new hire or existing employee, and the current and destination city and country.
2. Target dates: the move date and the start date at the destination, or "as soon as possible".
3. The employing entity before and after the move: the same company, another company in the group, an employer of record, or not decided yet.
4. The company's relocation policy or budget, or "none yet".

**Optional.** Use if given; otherwise leave a visible placeholder like `[relocation provider]`. Never invent amounts, dates, lead times, rules or policies.

- Permanent move or fixed-term assignment with a planned return, and who asked for the move (the company or the employee).
- Family members relocating, only if the person chooses to share it and it matters for permits or support, in general terms (for example "a partner and one school-age child"): no names, documents or health details.
- Whether a visa or work permit is needed, if already known, and any `visa-questions` or counsel output.
- Providers the company uses: relocation, immigration, payroll, tax adviser, benefits broker or pension provider.
- Quotes or known costs with currency; current benefits, pension and health cover; the work model at the destination.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From a `location-brief`, reuse the country, the employing option and its open questions; from an `offer-packet` summary, the role, start date and any relocation terms, word for word.
2. **Check the boundary.** If the company has no way yet to employ the person in the destination country (no entity, employer of record or decision), say so and offer `location-brief` first; the plan can go on with `[employing entity: to decide]`. Never assess visa eligibility, permit routes or processing times: they become questions for `visa-questions`.
3. **Frame the move.** Domestic or international; new hire or existing employee; permanent or fixed-term with a return. For a domestic move, keep contract, payroll, benefits, housing, registration and settling in, and drop immigration and cross-border tax unless the user says otherwise. For an existing employee, note that any change to their terms, employer or place of work may need their agreement and legal advice.
4. **No country rules from memory.** Permit types, processing times, tax residency, split-year treatment, social security coverage, registration duties, benefit continuity and the tax treatment of relocation benefits become `[check: …]` items or questions for a specialist. Use a rule only if the user provides it, or if the environment can search and you cite the source and its date; still mark it to confirm.
5. **Build the timeline** in five phases: decision and offer → permits and approvals → pre-move → move → first 90 days after arrival. Use the dates given; set other steps relative to them (for example "move − [n] weeks"), with lead times only from the user or a provider (`[lead time: confirm with provider]`). If a permit is needed, mark every later date `[depends on permit]`.
6. **Build the checklist** by area, each task as `[ ]` with an owner (company, manager, relocation provider, counsel or immigration provider, tax adviser or payroll, employee) and a due date or phase:
   - **Immigration:** whether the person, and any family members relocating, need a visa or permit; documents and timing go to `visa-questions`.
   - **Contract and employing entity:** existing employee: transfer, assignment or secondment letter, or new contract, agreed in writing and reviewed by counsel; new hire: offer and contract reflect the destination and the employer (`offer-packet`).
   - **Payroll, tax and social security:** where payroll runs, home and host tax, split-year, social security coverage and tax on relocation benefits, all as questions for a tax adviser or payroll provider.
   - **Benefits, pension and health insurance:** what ends, what starts and any gap in cover between them.
   - **Housing and travel:** home search, temporary accommodation, shipping of belongings, travel to the destination.
   - **Family support:** schools, childcare and partner support, only if the company offers it and the employee wants it.
   - **Arrival:** registration on arrival `[check local requirements]`, a bank account for payroll if needed, other local set-up the employee asks for help with.
   - **Language and cultural support**, and **return or repatriation terms** for an assignment or an early end.
   - **Start at the destination:** cross-border blockers in `start-dependencies`; onboarding at the new site (`first-week`).
7. **Lay out the support package.** From the policy, list each component with offered (yes or no), amount or limit as given, and conditions (eligibility, time limits, receipts, repayment). Without a policy, list common components as options with `[to decide]` and no amounts: pre-move visit, travel, shipping, temporary accommodation, home-finding help, immigration fees and support, tax advice, language lessons, settling-in support, school search, partner career support, a lump sum, time off to move, return support. Flag any repayment or clawback clause for legal review.
8. **Cost only what is given.** List each cost with currency, payer and source; total by currency; convert only with an FX rate the user gives; mark unquoted items `[quote needed]`. For a budget across several hires, point to `budget-note`.
9. **Collect the questions for specialists:** immigration (→ `visa-questions`), employment counsel (→ `counsel-brief`), tax adviser or payroll, benefits broker or pension provider, relocation provider.
10. **Plan settling in:** a buddy at the destination (`buddy-guide` in the onboarding plugin), check-ins about 2 weeks and 30, 60 and 90 days after arrival, one named contact for problems, and any time off the policy gives.
11. **Check and offer next steps.** Run the bias and privacy checks below, list decisions and placeholders, then offer `visa-questions`, `counsel-brief` or `start-dependencies`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Relocation plan: [Role], [origin city, country] → [destination city, country]
**Move:** [domestic / international] · [new hire / existing employee] · [permanent / assignment until [date]] · **Status:** draft for review
**Employing entity:** [before] → [after / employer of record / to decide] · **Move date:** [date] · **Start at destination:** [date]
**Family members relocating:** [as shared by the employee / not shared]
Immigration, employment, tax, social security and benefits rules depend on both countries: every `[check: …]` item needs a specialist's confirmation.

### Timeline
| Phase | Key steps | Owner | Target date |
|---|---|---|---|
| 1. Decision and offer | [agree the move, package and contract or offer] | [owner] | [date given / move − [n] weeks] |
| 2. Permits and approvals | [steps to confirm via `visa-questions`] | [owner] | [depends on permit] |
| 3. Pre-move | [housing, shipping, payroll and benefits set-up] | [owner] | [date] |
| 4. Move | [travel, arrival, registration, banking] | [owner] | [date] |
| 5. First 90 days after arrival | [settling in, check-ins, open items] | [owner] | [dates] |

### Checklist
#### [Area]
- [ ] **[Task]** · Owner: [owner] · Due: [date or phase] · [open question or `[check: …]`]
[One block per area: Immigration · Contract and employing entity · Payroll, tax and social security · Benefits, pension and health insurance · Housing and travel · Family support (only if offered and wanted) · Arrival · Language and cultural support · Return or repatriation · Start at the destination]

### Support package
| Component | Offered | Amount or limit | Conditions |
|---|---|---|---|
| [component] | [yes / no / to decide] | [as given / to decide] | [eligibility, time limit, receipts; repayment terms: legal review] |

### Costs (as given)
| Item | Amount | Currency | Paid by | Source |
|---|---|---|---|---|
| [item] | [amount / quote needed] | [currency] | [company / employee] | [policy / quote / user] |
**Known total:** [per currency] · **Still to quote:** [items]

### Questions for specialists
- **Immigration lawyer or provider** (`visa-questions`): [questions]
- **Employment counsel** (`counsel-brief`): [questions]
- **Tax adviser or payroll provider:** [questions]
- **Benefits broker or pension provider:** [questions]
- **Relocation provider:** [questions]

### Settling in
- **Buddy at the destination:** [buddy] · **Contact for problems:** [contact]
- **Check-ins:** [~2 weeks], [day 30], [day 60], [day 90] after arrival

**Decisions to make:** [list]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **No country rules from memory:** if asked what a country requires or how long a permit takes, say it must come from a specialist, the user or a cited source, and turn it into a question.
- **Inclusive language:** say "family members relocating" and "partner"; make no assumptions about marital status, gender, children or family type, and apply the policy in the same way to every family type.
- **Bias check:** apply the same support rules to comparable employees (same level and type of move) whatever their nationality, background, gender, age, disability or family situation; flag for review any difference the policy does not explain, including one that came from negotiation.
- **Employee's choice:** the employee decides what family details to share and which optional support to use; support never depends on sharing more than the task needs.
- **Privacy:** the plan needs role, locations, dates and entity. Use family and immigration details only if needed and shared voluntarily; keep passport, ID and health details out of the plan; send documents to providers through a secure channel the company uses, not email or chat; share the plan only with the people who act on it, using initials or the role title.
- **Honesty:** never invent amounts, dates, lead times or policies; leave visible placeholders.

## Limits and escalation

- Add one line: "Immigration, employment, tax, social security and benefits rules depend on both countries (and sometimes the region) and change often: confirm each point with a qualified specialist before acting." Give no legal, tax or immigration conclusions.
- Recommend an employment lawyer, tax adviser, immigration lawyer or benefits specialist, as relevant, before acting when:
  - an existing employee's contract, employer or place of work changes (transfer to another entity, assignment or secondment, new contract), or the company wants someone to move who has not agreed;
  - the package includes repayment or clawback if the person leaves, or other conditions tied to staying;
  - tax equalisation, split or shadow payroll, split-year treatment or social security coverage across countries is involved;
  - any visa or work permit is needed, for the person or family members relocating;
  - the move may change benefits, pension or health insurance rights, or leave a gap in cover;
  - the employee raises a concern about safety, discrimination or adjustments linked to the move.
