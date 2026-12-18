# Onboarding

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Onboarding skills for startups and SMBs that help you welcome a new hire, plan their first week and first 90 days, keep the manager on track and set up an onboarding buddy. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `welcome-pack` | Writes a pre-start welcome email and a welcome guide: company, team, who's who, tools, glossary, FAQs and who to ask for what. |
| `first-week` | Builds a day-by-day agenda for days 1 to 5: meetings, introductions, setup, learning, a small first contribution and daily check-ins. |
| `90-day-plan` | Drafts a shared 30-60-90 day plan for the new hire and their manager: outcomes, learning, key relationships, early wins and check-ins. |
| `manager-checklist` | Lists the manager's own onboarding actions from before the start date to day 90, with dates per phase. |
| `buddy-guide` | Briefs an onboarding buddy on their role, touchpoints, topics and boundaries, and writes a message introducing the buddy to the new hire. |

Typical chain: `welcome-pack` → `first-week` → `90-day-plan`, with `manager-checklist` and `buddy-guide` alongside. Each skill also accepts the same information pasted by hand, including a role brief or a first-day plan.

## Subagent (Cowork and Claude Code only)

`onboarding-lead` runs the chain above for one new hire, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install onboarding --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install onboarding@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `onboarding-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `first-week`, or just ask: "Plan the first week for our new engineer, fully remote".
- **Claude Code:** `/onboarding:<skill>` followed by your notes, for example `/onboarding:90-day-plan`, or just ask.

## Disclaimer

These skills produce drafts. Probation periods, working-time rules, mandatory training and what you may share with or ask of a new hire vary by country and contract. Review the output before using it and consult an employment lawyer where legal requirements apply.

License: MIT.
