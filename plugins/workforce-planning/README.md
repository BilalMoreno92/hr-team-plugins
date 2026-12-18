# Workforce Planning

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Workforce planning skills for startups and SMBs that help you check team capacity, map your org, plan headcount for the year, cost it and get each new role approved. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `capacity-check` | Compares a team's workload with the people available and returns the shortfall or slack, pressure points and options to rebalance. |
| `org-mapper` | Maps current or future structure as a Markdown org tree, a roles table and optional Mermaid code, with a review of spans and gaps. |
| `headcount-plan` | Builds a 12-month headcount plan by quarter with prioritised roles, rationale, timing and risks, plus an alternative scenario on request. |
| `budget-note` | Costs a headcount plan with the salaries and on-cost rates you provide: in-year and full-year impact, scenarios and assumptions. |
| `req-builder` | Writes a one-page approval request for one new or replacement role: need, impact, alternatives, cost, timing and approvers. |

Typical chains: `capacity-check` and `org-mapper` → `headcount-plan` → `budget-note`; `headcount-plan` → `req-builder` → `recruiting:role-brief`. Each skill also accepts the same information pasted by hand.

## Subagent (Cowork and Claude Code only)

`workforce-planning-lead` runs these chains, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install workforce-planning --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install workforce-planning@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `workforce-planning-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `headcount-plan`, or just ask: "Build our hiring plan for next year".
- **Claude Code:** `/workforce-planning:<skill>` followed by your notes, for example `/workforce-planning:budget-note`, or just ask.

## Disclaimer

These skills produce drafts. Employer on-costs, payroll taxes, working-time limits and the rules on restructuring or reducing headcount vary by country. The skills never assume country cost rates: provide your own figures, check them with finance or payroll, and consult an employment lawyer before any change that affects existing roles.

License: MIT.
