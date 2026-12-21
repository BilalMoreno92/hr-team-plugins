---
name: start-checklist
description: Builds the pre-start checklist for one accepted hire from the offer details, start date and work model, and returns dated tasks with owners for contract and paperwork, right-to-work check, payroll and benefits setup, equipment, accounts and access, and handover to the manager and onboarding, with country-specific items as placeholders to confirm. Use when the user asks what has to happen between offer acceptance and day one, or says things like "the candidate accepted, what do we need to do before they start", "build a pre-start checklist for our new hire", "make sure IT and payroll are ready for Monday's starter" or "track everything needed before the start date". Not for cross-border blockers such as permits, entity or payroll in another country (start-dependencies) or the manager's own onboarding actions (manager-checklist).
metadata:
  department: offers-and-starts
---

# Start checklist

Turn an accepted offer into one dated checklist of everything that must be ready before day one, with an owner for every task, so nothing is missed and every new hire gets the same careful, fair start.

## When to use

- A candidate has accepted and the team needs to know what has to happen before the start date, and who does it.
- The start date is close and someone wants to check that contract, payroll, equipment and accounts will be ready.
- A company without an HR team wants a repeatable pre-start routine to track for each hire.

Not for: permits, visas, a missing entity or payroll in another country (use `start-dependencies` in the international-hiring plugin), the manager's own onboarding actions (`onboarding:manager-checklist`), the first-day schedule and arrival or login instructions (`day-one-plan`), the welcome email and guide (`onboarding:welcome-pack`), the offer or its letter (`offer-packet`), approvals (`approval-tracker`) or the reference checks themselves (`reference-prep`).

## Inputs

Accept whatever the user has: an `offer-packet` summary, an `approval-tracker` status, a `start-dependencies` output whose blockers are cleared, pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role, team and manager (role titles are enough; no name needed), and full-time or part-time.
2. Start date, or how many weeks are left, and whether the offer is accepted in writing with any conditions still open (for example references or checks the company requires).
3. Work model and location: on-site, hybrid or remote; the country and region where the new hire will work and where the employing company is; whether they need a visa or work permit.
4. Who owns what at your company: HR or founder, IT or ops, finance or payroll (one person can cover several).

**Optional.** Use if given; otherwise leave a visible placeholder like `[payroll cut-off]`. Never invent legal requirements, documents, deadlines, benefits or tools.

- Benefits and pension the company offers, as stated in the offer or a policy.
- Standard equipment and tools for the role, the account activation policy and the building access process.
- Lead times: equipment ordering and shipping, payroll cut-off, any check provider's turnaround.
- Adjustments the new hire has asked for: only what the checklist must act on, never medical details.
- The HR, payroll or IT systems in use, if items should say where each task happens.

If the user only wants a quick draft, skip the questions and use relative dates and placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From an `offer-packet` summary, copy role, start date, work model, hours and offer conditions exactly; from an `approval-tracker` status, note any approval still open. If the offer is not accepted in writing or an approval is open, say so and mark items that spend money or create records (equipment orders, accounts, payroll) as "wait for acceptance".
2. **Check scope first.** If the new hire will work in a different country from the employing company, or needs a visa or work permit, stop: say that permits, entity and payroll in that country come first and point to `international-hiring:start-dependencies`. Build this checklist only for the in-country tasks once those are cleared, or when the user pastes a `start-dependencies` output; link its items rather than repeating them.
3. **Set the timeline.** Phases working back from the start date: On acceptance, Start − 3 weeks, Start − 2 weeks, Start − 1 week, Start − 2 days, Day 1 morning. With a start date, add absolute dates with weekdays, move any that fall on a weekend to the previous working day, and ask the user to adjust for public holidays. Use the lead times the user gives; otherwise label each one, for example `[assumption: 10 working days to ship equipment to a remote hire; confirm with supplier]`. If less than three weeks remain, merge the early phases into "Now", mark the critical-path items (contract, right-to-work, payroll cut-off, equipment) and say which may not be ready on time.
4. **Fill the task groups.** Each item is a `[ ]` with its group, owner role (HR/founder, IT/ops, finance/payroll, manager or new hire), due date and, where relevant, what it depends on. Default timing is in brackets; move items to fit the user's lead times.
   - **Contract and offer conditions:** send the contract for signature (written or reviewed by HR or counsel; this skill does not draft it) and get the signed copy back (on acceptance → start − 2 weeks). Complete only the conditions the offer states and the company requires, such as references (`reference-prep`) or checks, and record the outcome (start − 2 weeks). If a condition fails, stop and escalate.
   - **Right-to-work check:** schedule and complete it the same way for every hire, using the procedure and documents for the country of work: `[check local requirements]`. Never list accepted documents from memory. Due by the deadline local rules set; if unknown, plan it before the start date `[deadline to confirm]`. Record who checked, when and the outcome, stored securely.
   - **Payroll, tax, benefits and pension:** add the new hire to payroll before `[payroll cut-off]`; collect tax details `[country item to confirm]`; enrol in benefits and pension only as the company offers them, `[benefits as offered]` and `[pension: country item to confirm]` (start − 2 weeks).
   - **Mandatory new-hire documents and registrations:** whatever the law or the company requires at or before the start, such as written terms, notices or registrations: `[country item to confirm]`. Do not list them from memory.
   - **Equipment:** confirm the kit for the role and order it (start − 3 weeks); ship it to remote hires with tracking and have the new hire confirm receipt (start − 2 days); set it up at the desk for on-site hires (day 1 morning). Order any accessibility equipment or software from agreed adjustments with the rest, not later.
   - **Accounts and access:** request email and role tools with only the access the role needs (start − 2 weeks); create them ready for day 1 but not activated earlier than company policy allows `[activation policy]`, and activate them on day 1 morning; arrange building access or a badge for on-site and hybrid hires (start − 1 week); send login instructions through the company's secure method, never with the password in the same message (start − 2 days).
   - **Personal data:** collect only what payroll, tax, right-to-work and benefits need, plus an emergency contact if the company asks for one, through a secure channel such as the HR or payroll system or an encrypted form (on acceptance). Never ask for ID documents or bank details by email or chat in plain text. Note who can see them and `[retention period]`.
   - **Handover:** brief the manager on the start date, work model, open items and any adjustments the new hire agreed to share (on acceptance), and point them to `onboarding:manager-checklist` for their own actions; welcome email and guide with `onboarding:welcome-pack` and first-day schedule with `day-one-plan` (start − 1 week). Share with each person only what they need: the manager does not need ID copies, bank details or check results.
5. **Add the readiness check** at start − 2 days: contract signed, conditions met, right-to-work done or scheduled as local rules allow, payroll record complete, equipment received and working, accounts ready to activate. Anything not ready becomes a named action with an owner, or an escalation.
6. **Summarise by owner.** One table: each owner role, their open tasks, the next due date and any blocker.
7. **Check and offer next steps.** List every placeholder and labelled assumption, offer the checklist as a CSV block (Task, Group, Owner, Due, Depends on, Status) if the environment allows, and offer `day-one-plan` next.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Pre-start checklist: [Role title], [Team]

**Start date:** [date] · **Work model:** [on-site / hybrid / remote] · **Country of work:** [country/region] · **Hours:** [full-time / part-time]
**Offer status:** [accepted in writing on date / conditions open: list] · **Approvals:** [all approved / open: list]
Check [country/region] requirements for right-to-work, payroll, tax, benefits and new-hire documents before relying on this checklist.

### On acceptance ([date])
- [ ] **[Group] · [Task]** · Owner: [role] · Due: [date] · Depends on: [item, if any]

### Start − 3 weeks ([date])
### Start − 2 weeks ([date])
### Start − 1 week ([date])
### Start − 2 days ([date]): readiness check
### Day 1 morning ([date])
[Same item format in every phase.]

### Owner summary
| Owner | Open tasks | Next due | Blockers |
|---|---|---|---|
| HR / founder | [count: short list] | [date] | [none / item] |
| IT / ops | | | |
| Finance / payroll | | | |
| Manager | | | |
| New hire | | | |

**Assumptions to confirm:** [lead times and dates labelled as assumptions, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Inclusive language:** neutral wording and role titles; use the name the new hire gave. Ask one open question about adjustments or equipment that would help them start well, and handle the answer confidentially.
- **Bias check:** apply the right-to-work check and every offer condition the same way, at the same stage, to every hire for the role. Never check only some people, or ask for more or different documents, because of their name, accent, appearance or assumed nationality. Remote, part-time and on-site hires get the same equipment standard, access and handover.
- **Privacy:** the checklist itself needs only role, team, start date, work model and owners; use role titles or initials and suggest anonymising before sharing it. Personal data goes through a secure channel, only to the people who process it, and is kept no longer than `[retention period]`.
- **Security:** least-privilege access; no credentials in shared documents, tickets or plain-text messages.
- **Honesty:** never invent legal requirements, documents, deadlines, benefits, tools or lead times; a labelled placeholder or assumption beats a confident guess.

## Limits and escalation

- Right-to-work, payroll, tax, benefits, pension, registrations and new-hire documents depend on country and region. Always add the one-line check from the output format, and do not state legal conclusions.
- Recommend an employment or immigration lawyer, or a qualified specialist, before going further when: the right-to-work check cannot be completed, a document looks doubtful, or a visa or permit is involved (also see `international-hiring:start-dependencies`); an offer condition fails or a reference raises a concern (do not withdraw or change the offer from this checklist); background checks of any kind (criminal record, credit, health) are planned, since whether they are allowed, consent and timing vary by jurisdiction; the new hire is under 18; or the role is regulated and needs a licence, registration or vetting. In those cases the item becomes "pause, note the facts and contact HR or counsel".
