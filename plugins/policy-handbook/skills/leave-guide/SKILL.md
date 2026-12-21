---
name: leave-guide
description: Explains the company's leave types to employees in plain language from the company's own leave policy text, and returns an employee-facing guide covering each type of leave, who is eligible, how much, how to request it, what to expect and who to ask, taking every entitlement only from the policy given and leaving statutory points as placeholders. Use when the user asks to explain leave, write a leave guide or make the leave policy easier to understand, or says things like "explain our leave policy to staff", "write a guide to time off for employees", "how do I explain parental leave to the team" or "turn our leave policy into plain English". Not for writing the policy itself (policy-draft) or announcing a change (policy-notice).
metadata:
  department: policy-handbook
---

# Leave guide

Turn the company's own leave policy into a plain-language guide that tells employees which types of leave they can take, how much, how to ask for it and who to talk to, without adding a single entitlement the policy does not state.

## When to use

- Explaining the company's leave policy to employees for the intranet, the handbook or onboarding.
- A guide to one type of leave (for example parental or family leave) or to every type the policy covers.
- Refreshing the guide once a changed leave policy has been approved.

Not for: writing a leave policy (use `policy-draft`), changing the handbook or policy text (`handbook-update`), listing legal risks in the policy (`counsel-flags`), announcing a new or changed leave policy (`policy-notice` in employee-comms), an employee FAQ (`faq-writer` in employee-comms), or working out one person's entitlement or settling a dispute (route to HR).

## Inputs

Accept whatever the user has: the output of `policy-draft`, the leave policy or handbook leave sections pasted by hand, or a file if the environment can read one. Extract everything you can before asking anything.

**No policy, no guide.** If the user has no written leave policy, explain that this skill explains only the company's own policy and never describes statutory leave from memory, offer `policy-draft` to write one first, and stop.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The company's leave policy text or handbook leave section(s): the only source for entitlements, eligibility, pay and process.
2. Who the guide is for: all employees or specific groups (locations, contract types, part-time or shift workers), and whether any group has different rules.
3. The country or countries of employment: only to word the local-law placeholders and spot multi-country cases, never to fill in figures.
4. How employees request leave and who they ask (system, form, manager, HR contact), if the policy does not say.

**Optional.** Use if given; otherwise leave a visible placeholder like `[HR contact]`.

- Which leave types to cover (default: every type in the policy) and the format (full guide, one leave type or a short intranet page).
- Policy name, version and date, link to the full policy, leave year and booking system.
- Support the company confirms beyond the policy (for example an employee assistance programme): include it only as confirmed.
- Languages and accessible formats needed.

If the user only wants a quick draft, skip questions 2–4 and use placeholders; never skip the policy text.

## Steps

1. **Gather.** Read the policy and list each leave type it covers with its section number. Ask only for missing required items. If the policy is still a draft, mark the guide "Draft: based on a policy not yet approved".
2. **Extract, per leave type,** keeping every fact traceable to a section: what it is, who is eligible (length of service, contract type, part-time treatment), how much, pay during the leave, how to request it and the notice needed, any evidence required, what to expect (approval, booking rules, carry-over, keeping in touch, return to work) and who to ask. Copy figures, units (working or calendar days, hours, weeks) and conditions exactly as written and cite the section, for example "(policy section 4.2)". Do not round, convert or calculate; if the policy gives a pro-rata or accrual method, quote the method and say HR confirms each person's figure.
3. **Leave gaps visible.** Where the policy refers to the law ("statutory", "as required by law", "in line with local legislation"), write `[check local law: <what to check>]`, for example `[check local law: eligibility and pay for statutory parental leave in [country]]`. Where the policy is silent on something employees will ask, write `[policy does not say — ask HR]` and add it to the open questions. Never fill a gap from memory: no statutory minimums, legal figures, "typical" amounts or what usually applies. If the policy only names a leave type, say what it is for in one neutral sentence, with no eligibility, amounts or pay. Carry over `[check local law: …]` placeholders from a `policy-draft` unchanged.
4. **Screen before writing.** Open the output with a review box, for HR only, when:
   - the policy sets amounts, pay or eligibility for leave that may also be governed by law (for example annual, sick, parental or family leave, public holidays): list those sections and ask counsel to confirm they meet local requirements, never saying whether they do;
   - employees work in more than one country;
   - eligibility differs between groups in a way that could disadvantage a protected group (for example by gender, family type or part-time status);
   - the policy covers leave linked to pregnancy, disability or health;
   - the wording is ambiguous or contradicts itself.
5. **Write the guide** with the template: short intro, quick-reference table, how to request leave, one section per leave type (the policy's order, or most-used first), privacy note, who to ask and the closing line. Include only leave types the policy covers; never add one it does not mention.
6. **Check.** Every figure and condition matches its cited section; nothing statutory is described; the language is plain and inclusive; each group's rules are stated wherever they differ.
7. **List open questions, local-law checks and placeholders,** then offer next steps: resolve open questions with HR, take review flags to `counsel-flags`, announce the guide with `policy-notice` and build an FAQ with `faq-writer` (employee-comms plugin), or a shorter or translated version.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
> **Review before publishing (HR only):** [Only if step 4 found a flag: what it is and who should check it. Otherwise remove this box.]

# Your guide to leave at [Company name]

**Based on:** [policy name, version or date] · **Applies to:** [groups] · **Guide date:** [date]

This guide explains the types of leave in our [policy name] in plain language: who can take them, how much, how to ask and who to talk to. Some points are also set by law where you work; HR completes those before publishing.

## Quick reference
| Type of leave | Who can take it | How much | Pay | How to ask and notice | Policy section |
|---|---|---|---|---|---|
| [Leave type] | [as in the policy] | [as in the policy] | [as in the policy] | [as in the policy] | [section] |

## How to request leave
1. **Check:** [where to see your balance or eligibility].
2. **Ask:** [how and whom to ask], at least [notice from the policy] before.
3. **Provide:** [only the evidence the policy requires, or "nothing extra"].
4. **Confirmation:** [who approves and how you will hear back].
5. **Before you go:** [handover or out-of-office, only if the policy or company asks].
6. **Coming back:** [who to tell; any return conversation].

**Unplanned absence:** [what to do on the day, as in the policy].

## [Leave type] (policy section [x])
- **What it is:** [one or two plain sentences]
- **Who can take it:** [eligibility, as in the policy]
- **How much:** [exactly as in the policy]
- **Pay:** [as in the policy, or [check local law: …]]
- **How to ask and notice:** [process and notice]
- **What you may need to provide:** [only what the policy requires]
- **What to expect:** [approval, booking rules, carry-over, keeping in touch, return]
- **Who to ask:** [role or contact]

[Repeat for each leave type in the policy.]

## Your privacy
You don't need to share medical or other personal details beyond what this policy asks for. [What the policy requires, for example a medical certificate after [x] days.] What you share is seen only by [who, as in the policy, or [policy does not say — ask HR]].

## Questions
Ask [HR contact] via [channel]. For questions about your own situation, talk to [HR contact] privately.

---
*This guide summarises [policy name]. If anything here differs from the policy, the policy applies. Guide date: [date].*

---
## For HR (remove before publishing)
**Open questions:** [question · owner, or "none"]
**Local-law checks:** [every [check local law: …] point, or "none"]
**Placeholders to fill:** [every placeholder left, or "none"]
```

## Good practice

- **Plain language:** "you" and "we", short sentences, no legal jargon; explain unavoidable terms once ("accrue: build up over time"). Keep it readable on a phone and easy to translate, and offer other languages and accessible formats.
- **Inclusive language:** cover every family type the policy covers (birth, adoption, surrogacy, fostering, partners, single parents) with the policy's own eligibility terms, otherwise neutral ones ("parent", "partner", "the parent giving birth"). Assume nothing about gender, family, religion, health or caring duties. If the policy uses gendered or narrow terms, keep them for accuracy and flag them for review with `handbook-update`.
- **Bias:** describe differences between groups exactly as the policy does, never smooth them over, and flag any that could disadvantage a protected group without calling it unlawful.
- **Privacy:** no names, individual cases or worked examples about real people. Say, where relevant, that requesting leave never requires sharing medical details beyond what the policy asks for, and that managers learn only what they need to approve the leave.
- **Tone:** neutral and supportive; never discourage taking leave ("only if really necessary") or hint at consequences the policy does not state.

## Limits and escalation

- Add one line: "Leave rights, pay and notice rules depend on the law and any collective agreements in [country/region]; this guide explains only our policy." State no statutory minimums, legal figures or legal conclusions.
- Recommend an employment lawyer or qualified HR specialist when the policy may fall below a legal minimum (flag it for counsel, never conclude), employees work in several countries (one guide per country, each checked), leave is linked to pregnancy, disability or health, or a collective agreement or works council covers leave.
- Questions about one person's entitlement, a refused request or a leave dispute never go in the guide: route them to [HR contact], and to counsel if a complaint or claim is raised.
