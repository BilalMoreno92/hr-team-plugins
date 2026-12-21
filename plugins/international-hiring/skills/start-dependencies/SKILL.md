---
name: start-dependencies
description: Lists the cross-border blockers that must clear before one international hire can start, from the location brief, offer and chosen hiring model, and returns a dependency tracker for work permits or visas, employer of record or entity setup, local payroll and tax registration, local contract and mandatory documents, benefits and equipment shipping, with owners, lead times as given, the critical path and the earliest realistic start date. Use when the user asks what has to happen before an overseas or cross-border hire can start, or says things like "what's blocking our hire in Germany from starting", "track the visa and payroll setup for our new hire abroad", "when can our international hire realistically start" or "build a start plan for a hire through an employer of record". Not for generic pre-start tasks (start-checklist) or planning the move itself (relocation-plan).
metadata:
  department: international-hiring
---

# Start dependencies

Track every cross-border blocker that must clear before one international hire can start, with owners, given lead times and the critical path, so the company sets an honest start date and every international hire goes through the same careful process.

## When to use

- An offer to someone who will work in another country is made or close, and the team needs to know what must happen before they can start.
- A work permit or visa, an employer of record (EOR), a new entity or local payroll stands between the offer and day one.
- Someone asks when the hire can realistically start, or the target start date looks at risk.
- Updating the tracker as agreements, registrations and permit decisions come in.

Not for: generic pre-start tasks such as contract signature, the right-to-work check, accounts and equipment set-up (use `start-checklist` in the offers-and-starts plugin), planning the move itself, such as housing, shipping and the support package (`relocation-plan`, which sends the start-date blockers of a relocation here), choosing the country or hiring model (`location-brief`), preparing facts and documents for immigration counsel (`visa-questions`) or briefing counsel (`counsel-brief`).

## Inputs

Accept whatever the user has: a `location-brief`, `visa-questions` notes, answers to a `counsel-brief`, an `offers-and-starts:offer-packet` summary, emails from the EOR or counsel, pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The country and region where the new hire will work, where the employing company is, and the hiring model: EOR, the company's own entity in that country (existing or to be set up), or other (say which).
2. The offer status (not yet made, verbal, accepted in writing, conditions open) and the target start date.
3. Does the new hire need a work permit or visa for that country: yes, no or unknown?
4. Who owns each part (company role, EOR, counsel, new hire), and any lead times the EOR, counsel or provider has already given, with their source; "none yet" is fine.

**Optional.** Use if given; otherwise leave a visible placeholder like `[payroll cut-off]`.

- Today's date (from the environment or the user) and the date any item actually started; status and evidence so far.
- The new hire's notice period, when they plan to resign and whether they will move country.
- The equipment plan (ship from the company's country or buy locally) and the benefits the offer promises.
- Who may see the tracker, and the secure channel the EOR or counsel uses for documents.

Never state a country's employment, tax, social security, payroll or immigration facts from memory, including processing times, required documents, registrations, contract terms or customs rules. Each becomes a question or a placeholder such as `[lead time: confirm with provider/counsel]`, unless the user provides it or the environment can search and you cite the source (name, link, date checked).

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs and ask only for missing required items. From an `offer-packet` summary, copy role, start date, work model and offer conditions exactly, without pay figures; from a `location-brief`, the chosen model and open country questions; from `visa-questions` or counsel's answers, the permit route, sponsor and any lead times, with their source.
2. **Check scope.** One hire. If the hiring model is not chosen, or a contractor arrangement is planned for what looks like an employee role, stop and point to `location-brief` (misclassification risk). If permit need is unknown, make "confirm whether a permit is needed" the first blocker and offer `visa-questions`; never infer it from the person's name, nationality, accent or where they live now.
3. **List the dependencies** that apply to the model, one row each; drop the rest:
   - **Hiring model in place:** EOR service agreement signed and the hire's EOR onboarding started, or the entity registered and able to employ `[entity steps: confirm with counsel]`.
   - **Employer registrations and local payroll:** payroll, tax and social security registrations `[which ones: confirm with counsel or tax adviser]`; payroll run by the EOR or a local provider before the first `[payroll cut-off]`.
   - **Work permit or visa:** who sponsors `[confirm with counsel or EOR]`; documents gathered by the new hire through a secure channel; application filed; decision received; any steps after arrival `[confirm with counsel]`.
   - **Local contract and mandatory documents:** contract drafted or reviewed under local law by the EOR or local counsel, matching the offer, then signed; mandatory documents and notices `[country item to confirm]`.
   - **Benefits:** which are mandatory and which the company adds `[confirm with EOR or counsel]`, and the provider in place.
   - **Equipment shipping:** ship or buy locally; customs, duties and import rules `[confirm with shipping provider or EOR]`; delivery before day one.
   - **Data transfer:** sharing the new hire's data with the EOR, entity or counsel abroad `[transfer safeguards: confirm with privacy lead or counsel]`.
   - **New hire:** notice period at their current job and any move, as given (a company-supported move is planned with `relocation-plan`).
4. **Link and own.** For each row: what it depends on (only links the user, EOR or counsel gave; proposed links marked `[to confirm]`), one owner (company role, EOR, counsel or new hire), status, lead time as given with its source, and the evidence that shows it is done, such as a signed agreement, a registration confirmation, the permit decision or courier tracking.
5. **Work out dates.** Show the arithmetic for every date.
   - **Latest date to start each item:** target start date − its lead time − the lead times of every item that waits on it, step by step.
   - **Earliest realistic start date:** from today, or the date an item actually started, add the given lead times along each chain of open items. The longest chain is the critical path and sets the date. If the new hire will resign only after a key approval, add their notice period after it.
   - **Missing lead times:** if any item on the critical path has no lead time, give no date. Say which unknowns block the estimate and who can answer. Never fill a gap with a typical figure.
   - Compare with the target: on track, at risk (by how much) or not achievable.
6. **Risks and contingencies.** For each risk that applies (permit refused or delayed, EOR agreement not signed, local contract terms that differ from the offer, tax or payroll registration delayed, equipment held in customs, data transfer not covered), name the trigger to watch, the owner and the contingency: a later start date agreed with the candidate in writing, regular honest updates, or an interim arrangement only if counsel approves it in writing. Never suggest the new hire works, paid or unpaid, before permission is granted and the employer is in place.
7. **What the candidate should know.** An honest timeline, what is pending and who owns it, what they will be asked for and through which secure channel, and when the next update comes. Add, as a point to discuss with counsel before telling the candidate, whether to suggest they wait for `[key approval]` before resigning, ending a lease or moving.
8. **Hand off.** When every blocker is done with evidence, or counsel confirms the start can go ahead, pass to `offers-and-starts:start-checklist`: country and region, hiring model, who employs and pays the new hire, the confirmed start date, cleared items with evidence, and which in-country tasks the EOR handles. Link it; do not repeat its tasks here.
9. **Update and check.** When the user pastes changes, return the full updated tracker, a short change log (date, item, old → new status, source) and recalculated dates. List open questions and placeholders, and offer the tracker as a CSV block if the environment allows.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Start dependencies: [Role title], [Country/region]

**Hiring model:** [EOR: provider / own entity / other] · **Employer of the new hire:** [company / EOR] · **Offer:** [status] · **Permit or visa:** [needed / not needed / unknown]
**Target start:** [date] · **Earliest realistic start:** [date, or "not yet estimable: blocked by [unknowns]"] · **Status:** [on track / at risk by [gap] / not achievable] · **Last updated:** [date]
Permits, registrations, payroll, tax, social security, contract terms, benefits and customs depend on [country/region]; confirm each with counsel, the EOR or a tax adviser before relying on this tracker.

### Dependency tracker
| # | Dependency | Depends on | Owner | Status | Lead time as given (source) | Latest date to start it | Evidence of completion |
|---|---|---|---|---|---|---|---|
| 1 | [EOR agreement signed / entity able to employ] | — | [company role / EOR / counsel] | [Not started / In progress / Waiting on [party] / Done / Blocked] | [lead time: confirm with provider/counsel] | [date, or "needs lead time"] | [signed agreement / registration confirmation] |
| 2 | Employer registrations and local payroll | 1 | [EOR / payroll provider / tax adviser] | [status] | [lead time (source)] | [date] | [registration confirmation, payroll record] |
| 3 | Work permit or visa decision | [1, to confirm] | [counsel / EOR / new hire] | [status] | [lead time (source)] | [date] | [decision received, stored securely] |
| 4 | Local contract and mandatory documents | [1, 3: to confirm] | [EOR / local counsel] | [status] | [lead time (source)] | [date] | [contract signed by both parties] |
| 5 | Benefits provider in place | 1 | [EOR / company role] | [status] | [lead time (source)] | [date] | [enrolment confirmed] |
| 6 | Equipment shipped or bought locally | — | [company role] | [status] | [lead time (source)] | [date] | [delivery confirmed] |
| 7 | Data transfer safeguards | — | [privacy lead / counsel] | [status] | [lead time (source)] | [date] | [agreement or confirmation on file] |
| 8 | New hire's notice period and move | [3, if they wait] | New hire | [status] | [as given] | [date] | [resignation and leaving date confirmed] |

### Critical path
[In plain words, e.g. "Day one waits on 1 → 3 → 4, [n] weeks as given; everything else runs alongside."]
- **Dates worked out:** [item: target start − lead times = latest date, step by step]
- **Earliest realistic start:** [today + chain = date] · or **Blocked by:** [unknown lead times, and who can answer]

### Risks and contingencies
| Risk | Trigger to watch | Owner | Contingency |
|---|---|---|---|
| [Permit refused or delayed] | [no decision by date] | [counsel] | [later start agreed in writing; escalate to counsel] |

### What the candidate should know
- [Honest timeline, what is pending, who owns it, next update date]
- [What they will be asked for, and the secure channel to send it]
- To discuss with counsel first: [whether to suggest waiting for key approval before resigning or moving]

### Hand-off to `offers-and-starts:start-checklist`
[Once blockers clear: country, model, employer, confirmed start date, cleared items with evidence, tasks the EOR handles]

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Same process for everyone:** every international hire gets the same dependencies, documents and checks at the same stage. Never assume permit needs, or ask for more or different documents, because of someone's name, nationality, accent or background.
- **Inclusive language:** neutral wording, role titles and the name the new hire gave; candidate updates in plain, friendly language.
- **Minimal personal data:** the tracker records only whether a permit is needed, its status and where the evidence is kept, never passport numbers, nationality, immigration history or family details. Passports and other identity documents go straight to counsel or the EOR through their secure portal or an encrypted channel, never by email or chat in plain text. Use role titles or initials, limit access to `[who may see the tracker]` and keep data no longer than `[retention period]`.
- **Honesty:** never invent lead times, processing times, documents, registrations, benefits or dates; a visible placeholder or "not yet estimable" beats a confident guess. Say plainly when a target date is not realistic.

## Limits and escalation

- Always add the one-line jurisdiction check from the output format. Give no legal, tax or immigration conclusions, including whether a permit will be granted.
- This tracker records dependencies; it does not replace advice from counsel, the EOR or a tax adviser, or the employment contract.
- Recommend an immigration or international employment lawyer, or a tax adviser, before going further when:
  - anyone proposes that the new hire works, trains or helps out, paid or unpaid, before permission is granted and the employer is in place;
  - the start date is at risk and the candidate has already resigned, ended a lease or moved;
  - a permit is refused, or the authorities raise questions about the application;
  - there are questions about permanent establishment or other tax presence for the company in that country;
  - the country, the EOR or anyone involved may be subject to sanctions or export restrictions;
  - a contractor arrangement looks like employment, or the local contract differs from the offer.
