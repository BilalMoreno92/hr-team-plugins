---
name: approval-tracker
description: Tracks the approvals a hire needs, from headcount sign-off to offer approval, from a list of approvers, a headcount request or an offer packet, and returns an approval table with who approves what, status, dates and blockers, the next action for each step and short reminder messages to approvers. Use when the user asks to track, chase or organise hiring or offer approvals, or says things like "who still needs to sign off this offer", "track approvals for our open roles", "write a reminder to the CFO to approve the hire" or "set up an approval checklist for offers". Not for writing the request itself (req-builder) or the offer (offer-packet).
metadata:
  department: offers-and-starts
---

# Approval tracker

Track every sign-off a hire needs, from headcount approval to the final offer, so the hiring team knows who still has to decide, by when, and what is blocking the offer or the start date.

## When to use

- Tracking the approvals for one hire or a small batch of open roles, from headcount to final offer sign-off.
- Finding out who still has to approve an offer, and what is blocking it.
- Chasing a pending approver with a short, polite reminder.
- Setting up a simple approval checklist when the company has no defined chain yet.
- Updating the tracker as decisions come in.

Not for: writing the headcount request or its business case (use `req-builder` in the workforce-planning plugin), preparing the offer, offer letter or counter-offer (`offer-packet`), reference checks (`reference-prep`) or pre-start tasks once the offer is accepted (`start-checklist`).

## Inputs

Accept whatever the user has: a list of approvers, the output of `req-builder` (its Approval table), an `offer-packet` summary, an email thread or notes on who has signed off, an existing tracker, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The role or roles covered (title and team) and where each stands: headcount not yet approved, approved and hiring, or candidate chosen and offer in preparation.
2. The approval steps and approvers your company uses (role titles are enough), or "no defined chain", so a simple one can be proposed.
3. What has been requested or decided so far: status and dates per step, or "nothing yet".
4. The target offer date or start date, or "flexible".

**Optional.** Use if given; otherwise leave a visible placeholder like `[due date]`. Never invent approvers, approval policies, thresholds, dates or decisions.

- Exceptions needing extra sign-off: pay above the band, sign-on bonus, relocation, visa sponsorship, a level or title change, a non-standard contract or start date.
- The company's approval policy or thresholds, and usual turnaround per approver.
- Lead times after the last approval: preparing and sending the offer, the candidate's decision time, notice period, pre-start tasks.
- Each approver's preferred channel (chat or email) and known absences.
- Who owns the tracker (role) and who may see pay data.
- Country of employment, if works council consultation, pay transparency or sponsorship rules might apply.

If the user only wants a quick draft, skip the questions, use placeholders and mark every proposed step `[to confirm]`.

## Steps

1. **Gather.** Read the inputs and ask only for missing required items. From `req-builder`, take the role, team, level, target start and its Approval table (approver roles, decisions, conditions, dates) word for word; from `offer-packet`, the role, the terms that need approval and any exception, without copying pay figures into the tracker.
2. **Check scope.** One hire or a small batch of roles (about 10 at most; for more, suggest one tracker per batch, at role level). Writing the request itself belongs in `req-builder`; drafting or changing the offer, in `offer-packet`.
3. **Set the chain.** Use only the steps and approvers the company actually uses, in its order. Check against the typical steps: headcount or requisition, budget, offer terms, exceptions (pay above band, sign-on bonus, relocation, visa sponsorship), final sign-off. With no defined chain, propose a simple one, for example hiring manager → budget owner → founder or CEO, plus one approver per exception, and mark every step and approver `[to confirm]`. Use approver names only if the user gave them.
4. **Fill the table.** One row per step per role, with the columns in the output format. Copy decisions and conditions exactly as given; never mark a step approved unless the user says so. Flag overdue steps (due date passed, still pending) and steps not yet requested that later steps depend on.
5. **Map the critical path.** Say which approvals block the offer and which block the start date. With a target start date and lead times, work back to the latest date each approval is needed and show the arithmetic (start date − pre-start tasks − notice period − candidate decision time − offer preparation = latest final sign-off; each earlier step = the next step's latest date − its turnaround). Missing lead times stay `[lead time]`, never guesses. Note steps that can run in parallel and approvers who will be away.
6. **Write reminders.** For each pending approver, a chat version (2–3 lines) and an email version (subject and 4–6 lines): exactly what they are asked to approve, for which role, by when and why that date matters, where the documents are, and how to reply (approve, approve with conditions, reject or ask a question). Reference the offer packet or request instead of repeating pay. Keep the tone polite and neutral, and never imply the decision is already made. Write escalation reminders to an approver's manager only if the user asks.
7. **Add the audit note.** Record each decision with date, approver role and conditions in a lasting form (email or HR tool, not only a chat reaction); state who can see pay data and where the tracker is kept.
8. **Update on request.** When the user pastes changes, return the full updated table, a short change log (date, step, old → new status, source), the recalculated critical path and refreshed reminders for steps still pending.
9. **Check and hand off.** Run the checks in Good practice, list open questions and placeholders, and offer the table as a CSV block for a spreadsheet (or a file if the environment can create one). Once every step is approved and the candidate has accepted, hand off to `start-checklist` with role, team, start date and any approved condition that creates pre-start work, such as relocation or sponsorship.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Approval tracker: [Role title], [Team] · or [n] roles

**Tracker owner:** [role] · **Target offer date:** [date] · **Target start date:** [date] · **Last updated:** [date]

### Approvals
| Role | Step | What is approved | Approver (role) | Requested on | Due by | Status | Conditions or blockers | Next action | Owner |
|---|---|---|---|---|---|---|---|---|---|
| [Role] | Headcount | [New role / backfill, in plan or not] | [role] | [date] | [date] | [Not requested / Pending / Approved / Approved with conditions / Rejected] | [conditions, blocker or "none"] | [action] | [role] |
| [Role] | Budget | [band and cost, as in the request] | [role] | [date] | [date] | [status] | | [action] | [role] |
| [Role] | Offer terms | [offer as in the offer packet, see [link or location]] | [role] | [date] | [date] | [status] | | [action] | [role] |
| [Role] | Exception: [type] | [what deviates and why] | [role] | [date] | [date] | [status] | | [action] | [role] |
| [Role] | Final sign-off | [offer can be sent] | [role] | [date] | [date] | [status] | | [action] | [role] |

### Critical path
- **Blocks the offer:** [steps] · **Blocks the start date:** [steps]
- **Overdue or at risk:** [steps and why, or "none"]

| Step | Latest approval date | Worked out as |
|---|---|---|
| [Step] | [date] | [start date − lead times, step by step] |

### Reminders
**[Approver role]: [step] for [role], due [date]**
- **Chat:** [2–3 lines: what is needed, by when, where the documents are]
- **Email:** Subject: Approval needed by [date]: [step] for [role]
  [4–6 lines: what is asked, why the date matters, link to the request or offer packet, how to reply]

### Change log (updates only)
| Date | Role | Step | Change | Source |
|---|---|---|---|---|
| [date] | [role] | [step] | [old status → new status] | [email / meeting / tool] |

### Audit note
- Keep each decision with its date, approver role and conditions in [email / HR tool]; a chat reaction is not a record.
- Pay figures visible only to: [roles]. Reminders and this tracker point to [offer packet location] instead of repeating pay.
- Tracker kept in: [location] · access: [roles]

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

Leave out exception rows that do not apply, and the change log on the first version. Keep the table plain (no line breaks inside cells) so it pastes cleanly into a spreadsheet.

## Good practice

- **Consistent rules:** apply the same steps and evidence to every candidate for comparable roles. Record every exception with its reason. If exceptions (above-band pay, sign-on bonus, relocation) were approved for some candidates and refused for others in similar situations, flag the pattern for HR review as a possible pay equity issue, without concluding why.
- **Inclusive language and bias:** neutral wording in reminders; describe the candidate by role, never by personal characteristics, and keep approval speed and scrutiny the same whoever the candidate is.
- **Pay confidentiality:** show pay figures only to approvers who need them (budget, offer terms, pay exceptions); never put pay in group channels or reminders, and point to the offer packet instead.
- **Privacy:** role titles for approvers, and the candidate by role or initials. Record only what a step needs, for example "sponsorship needed: yes", never nationality or immigration details. Suggest anonymising before the tracker is shared.
- **Honesty:** never invent approvers, policies, thresholds, dates or decisions; say plainly when a target date is no longer realistic.

## Limits and escalation

- When the country is known and a step involves works council or employee representative consultation, pay transparency or visa sponsorship, add one line: "Some approval steps, such as works council consultation, pay transparency rules and sponsorship, depend on [country]; check them before the offer goes out." Give no legal conclusions.
- This tracker records decisions; it does not make them or replace the company's approval policy.
- Recommend HR leadership, a founder or an employment lawyer before going further when:
  - an offer was made or promised before the required approvals, since in some countries it may already be binding;
  - an exception was approved outside the normal chain, approvals were skipped or backdated, or one person approved their own request;
  - an approver has a conflict of interest, such as a relative or close personal relationship with the candidate: they should step aside and someone else approves;
  - an approval is withdrawn or rejected after the candidate has accepted or resigned from their current job;
  - the hire needs visa sponsorship or is cross-border (use the international-hiring plugin, starting with `location-brief`).
