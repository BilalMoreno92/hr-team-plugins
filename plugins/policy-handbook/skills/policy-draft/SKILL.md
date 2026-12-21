---
name: policy-draft
description: Drafts a new workplace policy from the company's decisions, notes or an outline, and returns a structured policy with purpose, scope, the rules the company has chosen, roles and responsibilities, how to raise questions and a review date, under a draft banner, with every legal point left as a check-local-law placeholder and a list of decisions still to make. Use when the user asks to write, create or draft a policy, or says things like "write a remote work policy for us", "draft an expenses policy", "we need a code of conduct" or "create a parental leave policy from these notes". Not for changing an existing handbook (handbook-update), explaining leave types to employees (leave-guide) or announcing a policy (policy-notice).
metadata:
  department: policy-handbook
---

# Policy draft

Turn the company's own decisions into a clear first draft of a new workplace policy that employees can follow and an employment lawyer can review, with every legal point left visibly open and nothing decided on the company's behalf.

## When to use

- Writing a new policy from decisions, notes or an outline: for example remote work, expenses, travel, equipment, a code of conduct or parental leave.
- Turning rough decisions into a structured policy, plus a list of what is still undecided, before talking to an employment lawyer.

Not for: changing an existing handbook or policy (use `handbook-update`), explaining leave types to employees (`leave-guide`), listing the legal risks in a draft for counsel (`counsel-flags`), or announcing the policy (`policy-notice` in the employee-comms plugin).

## Inputs

Accept whatever the user has: decisions, notes, an outline, meeting notes, an older policy the company owns or has the rights to reuse, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The policy topic and the problem it should solve.
2. Who it should cover: locations, teams and contract types, and whether contractors, interns or agency workers are in or out.
3. The decisions already made (amounts, limits, approval steps, eligibility the company chose), in the user's own words, or "not decided yet".
4. The country or countries (and region, where relevant) where the people covered work.

**Optional.** Use if given; otherwise leave a visible placeholder like `[policy owner]`. Never invent amounts, dates, entitlements, rules or sanctions.

- Policy owner and approver (roles), effective date, review cycle.
- Company name, related policies (handbook, code of conduct, IT security, expenses) and the tools or systems the policy relies on.
- Whether a works council, union or collective agreement is involved, or the policy touches entitlements employees already have.
- Tone (default: plain, friendly, direct), languages and where the policy will be published.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather and sort.** Read the inputs and sort every point into one of three kinds: a company decision (keep it exactly as given), an open decision, or a legal point. Ask only for missing required items. From an older policy, keep only what the user confirms still applies to this company.
2. **Screen the risk.** If the topic is discipline and grievance, whistleblowing, monitoring or surveillance, data protection, drug and alcohol testing, anti-harassment, redundancy or family leave, add the high-risk note under the banner: the topic is heavily regulated, the draft covers structure and company choices only, and counsel must review it before use. Add the same note for any escalation trigger in Limits. Still draft the structure and the company's choices.
3. **Write the header.** Banner first, word for word as in the template. Then title, version 0.1 (draft), owner, approver, effective date and review date, only as given; otherwise `[date]` and `[review date]`.
4. **Write purpose, scope and definitions.** Purpose in the company's words. Scope says who is covered and who is not; for contractors and other non-employees, follow the user's decision and add `[check local law: whether applying this policy affects their employment status]`. Define only terms the policy uses in a specific sense.
5. **Write the rules.** Group them by topic and number them. Use only the company's choices, as given: amounts, limits, approval steps, eligibility. Add no rules, examples, benefits or sanctions the user did not give.
   - **Not decided yet:** write `[decision needed: see Decisions to make, item N]` and add the item with 2–3 options and their trade-offs (cost, fairness, admin effort, employee experience). Never pick one.
   - **Set by law:** minimum entitlements, notice, eligibility, pay during leave, working time and rest, health and safety, data protection, anti-discrimination, record keeping, tax treatment. Write `[check local law: <what to check>]` instead of any figure or rule, even well-known ones, and even if asked.
   - **A company choice that may conflict with a legal minimum:** keep it as given and add `[check local law: confirm this meets the minimum in [country/region]]`.
   - **Consequences of breaches:** only if the user states them; otherwise refer to `[disciplinary policy]`.
6. **Add roles and responsibilities.** Employees, managers, the policy owner and any other function the rules rely on (finance, IT), using only roles the company has; otherwise `[role]`.
7. **Add how to ask, request exceptions and raise concerns.** A contact or channel, how to request an exception and who approves it, and an alternative route that bypasses the line manager. Suggest a non-retaliation commitment for the company to confirm, and add `[check local law: protections and reporting channels for raising concerns]`.
8. **Add related policies, review and changes.** Related policies as named, otherwise `[related policy]`. Review cycle as given, otherwise a decision to make. Say how changes are approved, recorded and announced, and add `[check local law: whether this policy is contractual and how it can be changed]`.
9. **Run the fairness check.** Rules must apply consistently to everyone in scope, and any discretion (exceptions, approvals) needs stated criteria. Flag rules that could indirectly disadvantage protected or vulnerable groups (part-time staff, parents and carers, disabled employees, religion or belief, age, pregnancy, remote or shift workers, people working in a second language), with options to review. The user decides.
10. **Check and offer next steps.** Every rule traces to an input or is a placeholder; no legal figure or legal conclusion appears; the banner is at the top. List the decisions to make, the local-law checks and the placeholders. Offer `counsel-flags` to prepare the lawyer review, then `handbook-update` to insert the approved policy into the handbook and `policy-notice` (employee-comms plugin) to announce it.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
> **Draft — not legal advice.** Have an employment lawyer review this policy for [country/region] before you adopt it.
>
> **High-risk topic:** [Only for high-risk topics or escalation triggers: why this needs counsel, and that this draft covers structure and company choices only. Otherwise remove.]

# [Policy name]

| Version | Owner | Approved by | Effective date | Review date |
|---|---|---|---|---|
| 0.1 (draft) | [owner role] | [approver role] | [date] | [review date] |

## 1. Purpose
[Why the policy exists and what it aims to achieve, in the company's words.]

## 2. Scope
- **Applies to:** [groups covered: locations, teams, contract types]
- **Does not apply to:** [excluded groups, or "no exclusions"]
- **Contractors and other non-employees:** [in or out, as decided] [check local law: whether applying this policy affects their employment status]

## 3. Definitions
- **[Term]:** [meaning in this policy]

## 4. Policy
### 4.1 [Topic]
1. [Company rule, exactly as decided]
2. [decision needed: see Decisions to make, item 1]
3. [check local law: what to check]

## 5. Roles and responsibilities
| Role | Responsibilities |
|---|---|
| Employees | [what they do under this policy] |
| Managers | [approvals, support, consistent application] |
| [Policy owner] | [owns, explains, reviews and updates the policy] |

## 6. Questions, exceptions and concerns
- **Questions:** [contact or channel]
- **Exceptions:** [how to request one, who approves it, how decisions are recorded]
- **Concerns:** [manager, HR, or an alternative contact outside the line]. [Suggested, to confirm: No one will be treated unfairly for raising a question or concern in good faith.] [check local law: protections and reporting channels for raising concerns]

## 7. Related policies
- [Related policy]: [link]

## 8. Review and changes
[Owner role] reviews this policy every [review cycle], and sooner if the law or the business changes. Changes are approved by [approver role], recorded below and announced before they take effect. [check local law: whether this policy is contractual and how it can be changed]

| Version | Date | Change | Approved by |
|---|---|---|---|
| 0.1 | [date] | First draft | [approver role] |

---

## Decisions to make
| # | Decision | Options | Trade-offs | Who decides |
|---|---|---|---|---|
| 1 | [open point] | A: [option] · B: [option] | [cost, fairness, admin effort, employee experience] | [decision owner] |

## Local-law checks for counsel
- [Every check-local-law placeholder above, in order]

## Fairness review
- [Rule] could disadvantage [group] because [reason]. Options: [adjustment or alternative]. [Or: "No issues found; reviewed for part-time staff, carers, disabled employees and religion or belief."]

**Placeholders to fill:** [list every placeholder left, or "none"]
```

Remove empty sections such as Definitions when the policy needs none, but always keep the banner, Decisions to make (or "none"), the local-law checks and the fairness review.

## Good practice

- **Company choices only:** the draft records what the company decided; it never fills gaps with typical practice, decides an open point or states what the law requires. If the user asks for "the legal minimum", keep the placeholder and say this skill does not state law.
- **Plain language and accessibility:** short sentences, active voice, "you" for employees and "we" for the company, headings and numbered rules, jargon explained once. Make it work when read aloud, translated or printed.
- **Inclusive language:** gender-neutral wording; "parents", "partners", "caregivers" rather than assumptions about family; never assume religion, health, abilities or age.
- **Bias:** discretion without criteria leads to unequal treatment; give every approval or exception step a stated basis and an owner.
- **Privacy:** the policy needs no personal data. Do not name people or cases that prompted it; use roles, not names. Where the policy involves processing employee data (receipts, health information, location, device use), add `[check local law: data protection requirements]`.
- **Reused text:** adapt only policies the company owns or has the rights to reuse, and check every rule against the company's own decisions.

## Limits and escalation

- Legislation is generic: the banner and the `[check local law: …]` placeholders are the jurisdiction warning. Never say whether a rule is lawful, enforceable or contractual.
- Recommend an employment lawyer before the policy is adopted, with a visible note, when the topic is high-risk (see step 2); the workforce is in more than one country (separate versions may be needed); a works council, union or collective agreement is involved (consultation may have to come first); the policy reduces entitlements employees already have or changes contract terms; or the policy treats groups differently in a way that could be discriminatory.
- If the request is really to change an existing policy or handbook, hand over to `handbook-update`; for an individual employee case, `case-notes`.
