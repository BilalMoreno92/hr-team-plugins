# International Hiring

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. International hiring skills for startups and SMBs that help you think through hiring in a new country, track cross-border start blockers, plan relocations, prepare visa questions and brief immigration or international employment counsel. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `location-brief` | Compares hiring options in general terms (employer of record, own entity, contractor), lists the questions to answer for the country and flags risks such as contractor misclassification. |
| `start-dependencies` | Tracks the cross-border blockers before an international hire can start (permits, entity or employer of record, local payroll and contract) and the earliest realistic start date. |
| `relocation-plan` | Plans an employee's move to another city or country: timeline, checklist with owners, the company's support package and questions for specialists. |
| `visa-questions` | Prepares the facts, documents and questions for an immigration lawyer or provider, without assessing eligibility. |
| `counsel-brief` | Writes a ready-to-send brief for immigration or international employment counsel: context, facts, decisions, questions and deliverables. |

Typical chains: `location-brief` → `visa-questions` → `counsel-brief` → `start-dependencies` → `offers-and-starts:start-checklist`; `relocation-plan` → `visa-questions` → `counsel-brief`. Each skill also accepts the same information pasted by hand.

These skills never state a country's employment, tax or immigration rules from memory. They turn them into questions to verify, unless you provide the rules or the environment can search and cite a source.

## Subagent (Cowork and Claude Code only)

`international-hiring-lead` runs these chains for one hire or move, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install international-hiring --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install international-hiring@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `international-hiring-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `location-brief`, or just ask: "Should we use an employer of record or open an entity to hire in Portugal?".
- **Claude Code:** `/international-hiring:<skill>` followed by your notes, for example `/international-hiring:counsel-brief`, or just ask.

## Disclaimer

These skills prepare questions and plans, not legal, tax or immigration advice. Hiring across borders involves local employment, tax, social security, permanent establishment and immigration rules. Confirm everything with qualified local counsel, an employer of record or a tax adviser before making offers or setting start dates.

License: MIT.
