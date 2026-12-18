# Policy & Handbook

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Policy and employee relations skills for startups and SMBs that help you draft policies, keep your handbook up to date, explain leave to employees, prepare questions for your employment lawyer and keep factual notes on employee relations cases. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `policy-draft` | Drafts a new policy from your decisions: purpose, scope, rules, responsibilities and review date, with every legal point left as a placeholder to check. |
| `handbook-update` | Revises an existing handbook or policy: revised sections, before-and-after table, change log and consistency checks. |
| `leave-guide` | Explains your company's leave types to employees in plain language, using only the entitlements in your own policy. |
| `counsel-flags` | Lists the legal and risk points in a policy or case to raise with an employment lawyer, with the facts and questions counsel will need. |
| `case-notes` | Turns notes on a grievance, conduct concern or investigation into a neutral chronology, evidence list and next steps, without conclusions. |

Typical chains: `policy-draft` → `counsel-flags` → `handbook-update`; `case-notes` → `counsel-flags`; `policy-draft` or `leave-guide` → `employee-comms:policy-notice` to announce. Each skill also accepts the same information pasted by hand.

## Subagent (Cowork and Claude Code only)

`policy-handbook-lead` runs these chains, stopping after each deliverable for your approval. It always stops after `counsel-flags` until you confirm your lawyer has reviewed the flags or explicitly choose to continue, and it stops at once on urgent flags such as safety risks, harassment or discrimination allegations, whistleblowing or active litigation. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install policy-handbook --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install policy-handbook@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `policy-handbook-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `policy-draft`, or just ask: "Write a remote work policy for us".
- **Claude Code:** `/policy-handbook:<skill>` followed by your notes, for example `/policy-handbook:case-notes`, or just ask.

## Disclaimer

These skills produce drafts, not legal advice. They never state statutory minimums or legal conclusions: every legal point is left for you to check for your country. Have policies, handbook changes and anything about an employee relations case reviewed by an employment lawyer before you rely on them.

License: MIT.
