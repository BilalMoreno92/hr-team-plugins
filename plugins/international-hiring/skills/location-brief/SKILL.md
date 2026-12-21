---
name: location-brief
description: Prepares a brief for hiring in a new country or location from the role, the candidate's location and the company's setup, and returns the hiring options compared in general terms (employer of record, own entity, contractor), the questions to answer for that country on employment, tax, payroll, benefits and immigration, the risks to check, including contractor misclassification, and next steps, without stating country rules from memory. Use when the user asks about hiring someone in another country or opening a new location, or says things like "can we hire someone in Portugal", "should we use an employer of record or open an entity", "what do we need to check before hiring abroad" or "we want to hire a remote engineer in another country". Not for the dated start blockers once the hire is decided (start-dependencies) or questions for an immigration lawyer (visa-questions).
metadata:
  department: international-hiring
---

# Location brief

Turn a planned hire in a new country or location into a decision-ready brief for founders, managers and HR: the hiring models compared in general terms, the country questions to verify and who answers each, the risks and the next steps, with no country rules stated from memory.

## When to use

- A role could be filled by someone who lives, or wants to work, in a country where the company has no entity or employees yet.
- Choosing between an employer of record (EOR), opening an entity, engaging a contractor or asking the person to relocate.
- Opening a new location or planning several hires in one country, for example from a `workforce-planning:headcount-plan` or `req-builder` entry that lists an entity in the country as a dependency.

Not for: the dated start blockers once the hire is decided (use `start-dependencies`), the facts and questions for an immigration lawyer (`visa-questions`), a ready-to-send brief for counsel (`counsel-brief`), planning an employee's move (`relocation-plan`), costing the hire (`workforce-planning:budget-note`) or pre-start admin in a country where the company already employs people (`offers-and-starts:start-checklist`).

## Inputs

Accept whatever the user has: a `headcount-plan` or `req-builder` entry, the candidate's location, notes on the company's setup, provider quotes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The role and level, and how many hires are planned in that country over what period (one person, or a team over a number of months).
2. Where the person will live and work: country and region, remote or from an office or coworking space, and any regular work from other countries.
3. The company's setup: home country, countries where it has entities or employees, and any existing EOR, payroll provider or contractors in the target country.
4. Whether the person needs permission to work there: yes, no or unknown. Do not ask for nationality or immigration history.

**Optional.** Use if given; otherwise leave a visible placeholder like `[target start]`. Never invent costs, timelines, country rules or provider names.

- Target start date, expected hours (full-time or part-time) and duration (permanent, fixed period, project).
- What the person will do there beyond the role: negotiate or sign contracts, meet customers, use an office the company pays for, handle sensitive data or IP.
- Whether the person already works for the company from that country, and on what basis.
- Country facts, EOR quotes or advice from counsel or a tax adviser that the user already has: used as given, with source and date.
- A salary range, only to pass to providers for like-for-like quotes; costing stays in `budget-note`.

If the user only wants a quick draft, skip the questions: use `[country]`, `[number of hires]` and `[permit: unknown]` and say the brief is provisional.

## Steps

1. **Gather.** Read the inputs and ask only for missing required items. Refer to the person by role ("the engineer"), not by name.
2. **Check for urgency first.** Add the urgent line at the top when: someone already works in the country without a setup confirmed as compliant there (for example invoicing as a contractor while working like an employee, or paid through home-country payroll); the person's activities could give the company a taxable presence (permanent establishment), such as signing contracts, a local office or local revenue; or the country, the person or the payment route may be subject to sanctions or export controls. Advise not to extend or formalise the arrangement until counsel or a tax adviser has answered.
3. **Summarise the situation:** role, location and work pattern, number of hires and horizon, company setup, permit status, target start, and what is still unknown.
4. **Compare the hiring models in general terms** on speed to start, cost structure, control, compliance burden, scalability and employee experience. Use only these general descriptions; how a model works in this country becomes a question in step 6.
   - **EOR:** a provider is the legal employer in the country and runs contracts, payroll and benefits while the company directs the work. Usually quicker than an entity; the provider's fee comes on top of employment costs; terms follow the provider's local contract; suits one or a few hires; moving staff to an entity later needs a planned transfer.
   - **Own local entity:** a subsidiary or registered branch employs people directly. Slower, with set-up and running costs (registration, accounting, filings, payroll); full control; compliance sits with the company and its advisers; suits several hires, a long-term presence or local commercial activity.
   - **Independent contractor:** the person runs their own business and invoices for services. Fast and flexible with no payroll, but only for genuinely independent work (step 5); limited control over how and when work is done; no employee benefits or protections; IP and confidentiality rest on the contract.
   - **Relocation to a country where the company already employs people:** reuses existing contracts and payroll, but depends on the person's choice and right to work there (`visa-questions`), adds relocation support and the move itself (`relocation-plan`).

   Then name the options worth testing first and why, from the user's facts (number of hires, horizon, local commercial activity, permit status): a starting view to check with providers and counsel, not a recommendation.
5. **Add the misclassification warning** whenever a contractor is an option or already in place. Whether someone is genuinely self-employed depends on the real working relationship, not the contract's label, and on the tests used in that country, which can differ for tax, social security and employment law. Long-term, full-time or near full-time work, integration in the team, company-set hours, methods or tools, a single client and managing the person like staff all raise the risk. Never conclude that a role can be a contractor: make it a question for local counsel.
6. **List the country questions to verify,** grouped as in the output format, each with who answers it: the EOR provider, local employment counsel, a tax adviser, an immigration lawyer or provider, a data protection adviser or the company. Drop rows that do not apply and add role-specific questions. A fact the user gave goes in with its source; if the environment can search, add what an official source says with link and date, still marked "verify with [who]". Never answer from memory.
7. **Prioritise the risks:** High (urgent triggers, misclassification, permanent establishment, a permit that is needed or unknown with a fixed start date), Medium (fixable before an offer), Low (practicalities), each with a reason and an owner.
8. **Set next steps:** like-for-like quotes from EOR providers the user chooses; local employment counsel and a tax adviser (prepare the questions with `counsel-brief`); `visa-questions` if a permit is needed or unknown; once the model is chosen, `start-dependencies` for the dated blockers, then `offers-and-starts:start-checklist`. No offer or start date until counsel, the EOR provider or a tax adviser has confirmed the model and the key answers.
9. **Check and offer adjustments.** Run the bias check in Good practice, list every placeholder and offer the next skill.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Include the urgent line only when step 2 applies.

```markdown
> **Urgent — speak to [local employment counsel / a tax adviser] now:** [trigger]. Do not [extend the arrangement / sign / announce] until you have advice.

## Location brief: [role] in [country, region] · [date]

**Jurisdiction:** employment, tax, social security, permanent-establishment and immigration rules depend on [country] and change; this brief lists questions to verify, not answers or legal conclusions.

### 1. Situation
- **Role and level:** [role, level] · **Hires:** [n] over [period] · **Target start:** [date]
- **Location and work pattern:** [country, region] · [remote / office / coworking] · [other countries worked from, or "none"]
- **Company setup:** home country [country]; entities or employees in [countries]; existing EOR, payroll or contractors there: [list or "none"]
- **Permit needed:** [yes / no / unknown] · **Activities beyond the role:** [contracts, customers, office, or "none known"]
- **Still unknown:** [list]

### 2. Hiring models compared (general terms)
| | Employer of record | Own local entity | Independent contractor | Relocate to [existing country] |
|---|---|---|---|---|
| What it means | [general description] | [...] | [...] | [...] |
| Speed to start | [...] | [...] | [...] | [...] |
| Cost structure | [...] | [...] | [...] | [...] |
| Control | [...] | [...] | [...] | [...] |
| Compliance burden | [...] | [...] | [...] | [...] |
| Scalability | [...] | [...] | [...] | [...] |
| Employee experience | [...] | [...] | [...] | [...] |
| Fit with your facts | [...] | [...] | [...] | [...] |

**Options to test first:** [option]: [reason from the facts]. A starting view to check with providers and counsel, not a recommendation.

### 3. Contractor misclassification warning
[General warning from step 5 and the facts given that raise the risk.] Ask local counsel whether this working relationship could be treated as employment.

### 4. Country questions to verify
| Area | Questions | Who answers | Answer and source |
|---|---|---|---|
| Employment law | Contract form, language and mandatory terms? Probation, notice and termination? Working time and remote-work duties? Mandatory benefits and leave? Minimum pay and pay transparency? Collective agreements? Are EOR or staff-leasing arrangements allowed, restricted or time-limited? | Local employment counsel, EOR provider | [to verify] |
| Payroll and tax | Employer registration, and can a foreign company run payroll without a local entity? Income tax withholding? Employer and employee social security? Payroll filings and pay currency? Tax on equity? | Tax adviser, EOR or payroll provider | [to verify] |
| Permanent establishment and corporate tax | Could this person's presence or activities (contracts, a fixed place of business, local revenue) create a taxable presence? Which activities should wait? | Tax adviser | [to verify] |
| Benefits and pensions | Which benefits are mandatory and which customary? Pension and health cover? How do our benefits and equity plan extend there? | EOR provider, tax adviser | [to verify] |
| Immigration and right to work | Is a permit needed for this role and work pattern? Who can sponsor it? What right-to-work check applies, and how long does it take? | Immigration lawyer or provider (`visa-questions`) | [to verify] |
| Data protection | Can employee data go to the home country and to providers? Which notices, agreements and monitoring limits apply? | Data protection adviser, local counsel | [to verify] |
| IP and equipment | Does our IP assignment and confidentiality wording work locally, including through an EOR or contractor? Equipment shipping, import and security? | Local counsel, EOR provider, IT | [to verify] |
| Public holidays, language and practicalities | Public and regional holidays? Language required for contracts and policies? Time zone overlap expected? | EOR provider, local counsel, the company | [to verify] |
| Sanctions and export controls | Do sanctions or export controls affect employing, paying or sharing technology with someone there? | Counsel | [to verify] |

### 5. Risks to check
| Priority | Risk | Why it matters here | Owner | Check by |
|---|---|---|---|---|
| [High / Medium / Low] | [risk] | [facts that trigger it] | [role] | [date] |

### 6. Next steps
- [ ] Ask [EOR provider 1] and [EOR provider 2] for like-for-like quotes on [scope] · [owner] · [date]
- [ ] Brief local employment counsel and a tax adviser on sections 3–5 (`counsel-brief`)
- [ ] Permit needed or unknown: prepare `visa-questions`
- [ ] Model chosen: `start-dependencies`, then `offers-and-starts:start-checklist`; costing in `workforce-planning:budget-note`; an employee's move in `relocation-plan`

**No offer or start date until:** [counsel / EOR provider / tax adviser] confirms [model and key answers].
**Placeholders to fill:** [list every one, or "none"]
```

Keep sections 1, 4 and 5 self-contained so they can be pasted into `counsel-brief`, `visa-questions` or `start-dependencies`.

## Good practice

- **Inclusive language:** describe locations and candidates neutrally; ask for "professional proficiency in [language]", never "native speaker".
- **Bias check:** choose the location by what the role needs and what the law requires. Do not exclude or rank candidates by nationality, origin or where they live beyond lawful requirements (right to work, sanctions), and apply any condition such as relocating to every candidate in the same way. Remote and international hires get equal treatment: the same pay principles (any location adjustment follows a written policy), development, recognition and meeting times that work across time zones; note where a model gives different benefits and how the company will close the gap.
- **Privacy:** "permit needed: yes / no / unknown" is enough here. Nationality, passport, immigration history and family details go only to the immigration lawyer, as far as needed, through `visa-questions`. Use the role instead of the candidate's name and share the brief only with the people deciding.
- **Honesty:** never state country rules, costs, tax rates, timelines or provider names from memory, and never call a model "compliant", "legal" or "safe". Provider names come from the user; quotes are recorded as quotes with their date.

## Limits and escalation

- Employment, tax, social security, permanent-establishment and immigration rules depend on the country, often the region, and change often: this brief lists questions, never legal conclusions.
- Always recommend local employment counsel, an EOR provider and a tax adviser before an offer or a start date; this brief prepares those conversations and does not replace them.
- Someone already working in the country without a compliant setup, a possible permanent establishment, or a sanctioned or restricted country always gets the urgent line and a recommendation to speak to counsel or a tax adviser now.
- This skill never decides whether a role can be a contractor, assesses visa eligibility (`visa-questions` and an immigration lawyer), drafts employment contracts or contractor agreements, or chooses the hiring model for the company.
- An existing employee moving abroad may change their current terms: use `relocation-plan` after this brief and check with counsel before agreeing the move.
