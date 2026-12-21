---
name: handbook-update
description: Updates an existing employee handbook or policy from the current text and the agreed changes, and returns the revised sections, a before-and-after change table, a version and change log entry, consistency checks across the handbook, and a list of items needing legal review or employee notice. Use when the user asks to revise, update or clean up a handbook or existing policy, or says things like "update our handbook with the new hybrid rules", "revise the travel section of our handbook", "what changed between these two policy versions" or "make our handbook consistent". Not for writing a new policy from scratch (policy-draft) or announcing the change (policy-notice).
metadata:
  department: policy-handbook
---

# Handbook update

Revise an existing employee handbook or policy so it says exactly what the company agreed, in its own voice, with every change visible and traceable, checked against the rest of the handbook, and with the changes that need a lawyer or employee notice clearly flagged.

## When to use

- Applying agreed changes to sections of a handbook or policy, for example new hybrid rules, a revised travel section or a lawyer's accepted comments.
- Adding a newly drafted policy to the handbook and aligning the terms, cross-references and contents around it.
- Comparing two versions of a handbook or policy to list what changed.
- Reviewing a handbook for consistency: terms, defined words, contradictory rules, and outdated references to old policies, job titles, tools or contacts.

Not for: writing a new policy from scratch (use `policy-draft`), listing the legal risks in a policy for a lawyer (`counsel-flags`), explaining leave types to employees (`leave-guide`), or announcing the change to employees (`policy-notice` in the employee-comms plugin).

## Inputs

Accept whatever the user has: handbook or policy sections pasted as text, two versions side by side, the output of `policy-draft`, the output of `counsel-flags` with the lawyer's comments, or a file if the environment can read one. For a long handbook, the sections concerned plus the table of contents and any definitions section are enough. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The current text: the sections to change, the two versions to compare, or the part of the handbook to review for consistency.
2. For changes: what was agreed, section by section, and who approved it (role). A lawyer's comments count as agreed only once the user says they are accepted.
3. The country or countries where covered employees work, and whether any are represented by a union or works council or covered by a collective agreement.
4. Whether the handbook says it is non-contractual, or whether employment contracts refer to it ("not sure" is a valid answer).

**Optional.** Use if given; otherwise leave a visible placeholder like `[owner]`. Never invent policy content, dates, names or figures.

- Current version number, change log and numbering scheme; policy owner and approver; planned effective date.
- The reason for each change, in the user's words.
- House style: defined terms, how the handbook refers to the company and to employees, heading and numbering style.
- Current job titles, tools, systems and contact channels, to check references against.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather and pick the mode.** Read the inputs, ask only for missing required items, and confirm the mode: (a) apply agreed changes, (b) compare two versions, (c) consistency review. Modes can be combined, for example apply changes and then review consistency.
2. **Check contractual status.** If the handbook is contractual, contracts refer to it, or the user is not sure, flag every change to the terms it sets: changing contractual terms may need individual agreement and needs legal advice before publishing. A "non-contractual" statement does not settle this on its own; give no conclusion.
3. **(a) Apply the agreed changes.**
   - Change only what was agreed. Keep the company's voice, structure, numbering, headings, defined terms and formatting.
   - Return each changed section in full: **bold** for added or changed wording, ~~strikethrough~~ for removed wording.
   - Where a point depends on law (notice periods, minimum entitlements, thresholds, statutory deadlines), insert `[check local law: what to check]`, never a figure. Where the agreed change leaves a gap or clashes with another section, insert `[to decide: question]` and list it instead of writing a rule.
   - From a `policy-draft` output: place it where the user wants it (or suggest a place marked `[to confirm]`), align its defined terms with the handbook's, and list the text, cross-references and contents entries it replaces or affects.
   - Typos, broken cross-references and inconsistencies found along the way are suggestions: list them separately and do not apply them.
4. **(b) Compare two versions.** Match sections by number and heading, including moved, merged or split sections. List every addition, deletion and change, including small wording changes that alter meaning ("may" to "must", "should" to "will", deadlines, eligibility, scope, approvers). Mark each as substantive or editorial. Leave the reason as `[reason]` unless the user or the documents give it.
5. **(c) Review consistency.** Check for the same thing called by different names; defined terms used inconsistently or never defined; rules that contradict each other between sections; references to retired policies, old job titles, tools, systems, contacts or section numbers; and a missing or outdated version, date or owner. For each finding give where it is, the issue, a suggested fix and who should decide. Never resolve a contradiction by picking a side: show both and let the owner choose.
6. **Screen for legal review and employee notice.** Flag any change that reduces benefits or entitlements; changes contract terms or working conditions (pay, hours, place of work, duties); introduces or extends monitoring of employees; changes discipline, grievance or whistleblowing procedures; treats groups of employees differently; or applies to employees represented by a union or works council or covered by a collective agreement. Explain that some changes may require consultation, advance notice or individual agreement depending on the country and the contracts, add `[check local law: …]`, and give no legal conclusion.
7. **Version and change log.** Follow the company's numbering scheme. If there is none, propose one (for example a major step for substantive changes, a minor step for editorial ones) marked `[to confirm]`. Use `[date]` unless a date is given; owner and approver only as given.
8. **Check and offer next steps.** Every change traces to an agreed decision or an accepted lawyer's comment; nothing else changed; no legal figure was added. Offer `counsel-flags` for the flagged items, a clean copy without markup once approved, and `policy-notice` (employee-comms plugin) to announce the change.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
> **Draft — not legal advice.** Changes to a handbook or policy may need consultation, notice or individual agreement depending on the country and the employment contracts. Have the items in section 5 reviewed by an employment lawyer before publishing.

## Handbook update: [handbook or policy name] · v[new version]
**Mode:** [apply changes / compare versions / consistency review] · **Country:** [country/region] · **Contractual status:** [says non-contractual / contractual / referred to in contracts / unknown]

### 1. Revised sections
Key: **bold** = added or changed · ~~strikethrough~~ = removed

#### [Section number and title]
[The full section in the company's voice, with changes marked and `[check local law: …]` or `[to decide: …]` where needed.]

### 2. Changes before and after
| Section | Before | After | Reason | Type |
|---|---|---|---|---|
| [number and title] | [old wording, or "none (new)"] | [new wording, or "removed"] | [reason as given, or `[reason]`] | [substantive / editorial] |

### 3. Version and change log
**Version:** [current] → [new] [to confirm] · **Effective date:** [effective date]

| Version | Date | Owner | Approved by | Summary |
|---|---|---|---|---|
| [new] | [date] | [owner] | [approver] | [one line: what changed and in which sections] |

### 4. Consistency findings and suggestions (not applied)
| # | Where | Issue | Suggested fix | Decided by |
|---|---|---|---|---|
| 1 | [section] | [term mismatch / contradiction / outdated reference / broken cross-reference / typo / wording that excludes a group] | [suggestion] | [owner] |

### 5. Needs legal review or employee notice
| Change | Why flagged | What to check |
|---|---|---|
| [section: change] | [reduces an entitlement / changes working conditions / monitoring / discipline, grievance or whistleblowing / represented employees / contractual term / treats groups differently] | [check local law: whether consultation, notice or individual agreement is needed, and when] |

**Next:** run `counsel-flags` on the items above; once approved, announce the change with `policy-notice` (employee-comms plugin).
**Open questions:** [gaps and decisions needed, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

For mode (b), drop section 1 and use section 2 as the comparison. For mode (c), drop sections 1–3 unless the user asks to apply the fixes. Write "none" in section 5 only after screening every change.

## Good practice

- **Change only what was agreed:** no silent rewrites, tidy-ups or "improvements" to rules. Every edit has a row in the change table, so the table is the audit trail.
- **Never invent:** no policy content, entitlements, amounts, dates or names the user did not give, and no legal figures, even when asked "what is the minimum": use `[check local law: …]`. Existing figures in the handbook stay as written; list in section 5 any that look set by law so they can be confirmed.
- **Voice and structure:** keep the handbook's person ("we", "the company"), tone, terms and numbering. Renumbering is a suggestion unless agreed, and every cross-reference it would break is listed.
- **Inclusive language and bias:** gender-neutral wording ("they", "parents", "partner", "caregivers"). Flag, as suggestions, wording or rules that exclude or disadvantage groups (part-time, remote or frontline staff, people with disabilities or caring responsibilities, religion or belief, age), and any change that treats groups differently.
- **Accessibility:** plain language, short sentences and clear headings; consistent defined terms so readers can find every rule on one topic.
- **Privacy:** a handbook needs no personal data. Replace names in contacts or examples with roles or shared mailboxes, and never mention the case or person that prompted a change.

## Limits and escalation

- Add one line: "How a handbook or policy can be changed, including notice, consultation, individual agreement and publication, depends on [country/region] and on the employment contracts: check before publishing." Do not state legal conclusions.
- Recommend an employment lawyer or qualified specialist before publishing when a change reduces benefits or entitlements; changes contract terms or working conditions; introduces or extends monitoring; changes discipline, grievance or whistleblowing procedures; affects employees represented by a union or works council or covered by a collective agreement; treats groups differently; covers several countries; or would apply retroactively or to an open case.
- When the handbook is contractual, contracts refer to it, or its status is unknown, get advice before changing any term it sets.
- If an agreed change conflicts with a lawyer's comment, apply neither: show both and ask the user to settle it with counsel.
