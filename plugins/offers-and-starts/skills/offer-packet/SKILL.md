---
name: offer-packet
description: Prepares the offer for one chosen candidate from a debrief summary, role brief and approved pay details, and returns an offer summary, a script for the offer call, an offer letter draft marked for HR or legal review, and guidance for handling questions and counter-offers with a pay equity check, never the employment contract. Use when the user asks to make, write or negotiate a job offer, or says things like "draft an offer letter for our chosen candidate", "prepare me for the offer call", "the candidate asked for more money, how do we respond" or "put together the offer for the new designer". Not for tracking who must approve the offer (approval-tracker) or rejection and status messages (candidate-updates).
metadata:
  department: offers-and-starts
---

# Offer packet

Turn the hiring team's decision into a clear, fair offer for one candidate: the terms in one place, a script for the offer call, a letter draft for HR or legal review, and a consistent plan for questions and counter-offers.

## When to use

- The hiring team has chosen a candidate and needs to put the offer together and prepare the offer call.
- Drafting the offer letter that HR or an employment lawyer will review before it is sent.
- The candidate has questions or a counter-offer, and the team needs a fair, consistent response.

Not for: tracking who must approve the offer (use `approval-tracker`), rejection or status messages (`candidate-updates` in the recruiting plugin), choosing between candidates (the hiring team decides, with `debrief-summary` in the interviews plugin), or the employment contract (an employment lawyer).

## Inputs

Accept whatever the user has: the output of `debrief-summary` (interviews plugin), `role-brief` (recruiting plugin), `req-builder` or `budget-note` figures (workforce-planning plugin), approved pay details from finance, or a file if the environment can read one. Extract everything you can before asking anything. A first name or candidate ID is enough.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role title, level, team and the hiring manager's role.
2. The approved pay: base pay with currency and period, the role's band, and any variable pay or equity, exactly as approved.
3. Start date, location and work model, contract type and hours.
4. The country or region where the person will work, and what is needed now: the full packet, or only the call script, the letter draft or a response to a question or counter-offer.

**Optional.** Use if given; otherwise leave a visible placeholder like `[benefits]`. Never invent pay, benefits, policies, names or dates.

- Job-related reasons the team chose the candidate (the debrief's evidence by competency).
- Benefits, probation (only if the company uses one, as given), conditions (references, right-to-work check, other checks), offer expiry date.
- What is flexible and by how much (pay within the band, signing bonus, start date, remote days, title), and who approves changes.
- Pay of comparable peers at the same role and level, aggregated or by role, without names.
- The candidate's question or counter-offer as they put it; sender name and role; company name.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Take terms word for word from the inputs, note the source of each, and ask only for missing required items.
2. **Check readiness.** The hiring team decides who gets the offer: if that is not settled, say so and point to the decision-meeting agenda in `debrief-summary`. If pay or the offer still needs sign-off, mark the packet "pending approval" and offer `approval-tracker`. If references or checks are still open, ask whether to wait (`reference-prep`) or make the offer conditional on them (see Limits).
3. **Build the offer summary.** Every term only as given; anything missing stays a placeholder. Probation appears only if the company uses one; equity only as approved and "subject to the plan documents". Flag any term that differs from the role brief or the approved budget.
4. **Run the pay equity check.** Compare base pay with the band: flag an offer below the minimum or above the maximum, or say no band was given. Compare with peers at the same level only if the user gives that data: flag an offer above or below them, with the figures and without guessing a reason. Never base the offer on the candidate's current or past salary: asking for or using it is restricted in some places, and it carries past pay gaps forward.
5. **Write the offer-call script.** Open warmly with the news first; state the key terms clearly; explain why the team chose them, using only job-related evidence from the debrief (never personal traits, ratings or comparisons with other candidates); invite questions and listen; agree next steps and a response date that leaves reasonable time to decide. No pressure tactics, no exploding offers, no demand for an answer on the call.
6. **Draft the offer letter.** Review banner first. Summarise the terms and conditions from the offer summary, say that the full terms will be set out in the employment contract, and give the response date and how to accept. Never draft the contract itself, restrictive covenants (non-compete, non-solicitation), IP or confidentiality clauses, or equity plan documents: refer them to the lawyer.
7. **Prepare for questions and counter-offers.** For each likely topic, mark what is flexible only as the user stated, the limit, and a suggested response. Same rules for everyone: set the flexibility before the call, make the best offer you can within the band up front, and don't let negotiating style decide pay. Rerun the pay equity check on any revised figure; any change beyond the approved terms goes back through `approval-tracker`.
8. **Check.** Every term traces to an input or is a placeholder; the summary, script and letter match; bias and privacy checks done; the jurisdiction line added.
9. **Offer next steps:** the summary for `approval-tracker`; once accepted, `start-checklist`; messages to the other candidates with `candidate-updates`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Offer packet: [first name or candidate ID] · [role] · [level]
**Status:** [draft / pending approval / approved] · **Country:** [country/region] · **For:** [hiring manager role, HR]

### 1. Offer summary
| Term | Detail | Source |
|---|---|---|
| Role · level · team | [role] · [level] · [team] | [role brief] |
| Reports to | [manager role] | |
| Start date | [start date] | |
| Location / work model | [location] · [on-site / hybrid / remote] | |
| Contract type · hours | [contract type] · [hours] | |
| Base pay | [amount, currency, period] (band [band]) | [approved by] |
| Variable pay | [as approved, or "none"] | |
| Equity | [as approved, subject to the plan documents, or "none"] | |
| Benefits | [benefits] | |
| Probation | [as given, or "not used"] | |
| Conditions | [references / right-to-work check / other, as given] | |
| Offer expires | [expiry date] | |

### 2. Pay equity check
| Check | Result |
|---|---|
| Offer vs band | [within / below / above] [band] |
| Offer vs same-level peers | [within / above / below the range given] or "no peer data given" |
| Salary history | Not used |
**Flags for review:** [each flag with its figures, or "none"]

### 3. Offer-call script
1. **Open:** "Hi [first name], thank you for your time through the process. I'm delighted to offer you the [role] role."
2. **Key terms:** [base pay, variable pay, equity, start date, work model, conditions]
3. **Why you:** [1–2 job-related strengths from the debrief]
4. **Questions:** "What questions do you have? What matters most to you in this decision?"
5. **Next steps:** "You'll receive the written offer by [date]. Could you let us know by [response date]? Call me with any questions."
**Avoid:** pressure, exploding deadlines, asking about current or past pay, promising anything not in the summary.

### 4. Offer letter draft
> **Draft: review by HR or an employment lawyer before sending — an offer letter can be legally binding.**

**Subject:** Offer of employment: [role] at [company]

Dear [first name],

[Warm opening: we are pleased to offer you the role of [role] in [team], reporting to [manager role].]

[Key terms as a short list: start date, location and work model, contract type and hours, base pay, variable pay, equity (subject to the plan documents), benefits, probation if used.]

[Conditions, only as given: this offer is conditional on [conditions].]

The full terms of your employment will be set out in your employment contract.

[To accept, [acceptance method] by [response date]. Questions: [contact].]

[Sign-off] · [Sender name], [sender role], [company]

### 5. Questions and counter-offers
| Topic | Flexible? | Limit (as given) | Suggested response |
|---|---|---|---|
| Base pay | [yes / no] | [band maximum or approved limit] | [response] |
| [Start date / signing bonus / remote days / title] | [yes / no] | [limit] | [response] |
**How to respond:** thank them, ask what matters most, check the request against the band and peers, reply by [date] with one considered answer.
**When to say no:** outside the approved limit, an unjustified gap with same-level peers, or a contractual term (refer to the lawyer).

### After acceptance or decline
- **Accepted:** send the reviewed letter, then `start-checklist`; tell the other finalists with `candidate-updates`.
- **Declined:** thank them, ask for job-related feedback, close kindly with `candidate-updates`; the hiring team decides any next offer against the bar.

**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Only given terms:** never fill pay, benefits, policies, dates or names from memory or market data. If asked what is typical, say it must come from the company's band, finance or a salary survey the user has.
- **Fair negotiation:** people less likely to negotiate should not end up paid less. Apply the same flexibility to every candidate for the role, base any change on band, level and peers, and if one offer improves, check whether same-level peers need a review.
- **Bias check:** reasons and responses stay job-related; nothing about age, gender, pregnancy or family plans, caring duties, health or disability, religion, nationality or origin, accent or appearance.
- **Inclusive language:** plain, gender-neutral wording; invite the candidate to ask for any reasonable adjustments for their start.
- **Privacy:** use a first name or ID; keep date of birth, home address, ID numbers and salary history out of the packet; peer pay aggregated or by role, never named; share only with the hiring manager, HR and approvers.
- **Honesty:** promise nothing that is not approved (pay reviews, promotion timelines, remote arrangements) and never predict what equity will be worth.

## Limits and escalation

- Add one line: "Offer letter requirements, pay transparency, salary history rules, probation and mandatory contract content depend on [country/region]: have HR or an employment lawyer check the offer before it is sent." Give no legal conclusions.
- Recommend an employment lawyer or qualified specialist when:
  - any contractual drafting is requested: the employment contract, restrictive covenants, IP or confidentiality terms;
  - the offer includes equity grants or plan terms, or is an executive offer (severance, change of control);
  - the offer involves relocation or a visa or work permit (see the international-hiring plugin);
  - the offer is conditional on background, criminal record, credit, health or similar checks;
  - an offer may be withdrawn or changed after it was made;
  - the candidate raises discrimination or pay equity concerns.
- If the pay equity check shows a gap that job-related factors don't explain, raise it with HR before the offer goes out.
