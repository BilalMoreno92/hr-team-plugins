# Employee Comms

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Internal communications skills for startups and SMBs that help you write company updates, announce policies and changes, prepare FAQs and manager Q&As, and report survey results back to your people. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `company-update` | Writes an all-staff update (email or intranet) with highlights, progress, people news and asks, plus a short version for team chat. |
| `policy-notice` | Announces a new or updated policy: what changes, who it affects, when, what to do and where to read it, plus a short reminder and an optional acknowledgement request. |
| `faq-writer` | Turns any announcement into an employee FAQ and a manager Q&A with the hard questions, suggested answers and what not to say. |
| `change-message` | Plans and writes the communication of an organisational, process, tool, leadership or location change: sequence, all-staff message, manager briefing and timeline. |
| `survey-summary` | Shares survey results with employees: response rate, themes, what's going well, what needs work and a list of actions, protecting anonymity. |

Typical chain: `company-update`, `policy-notice` or `change-message` → `faq-writer`; `survey-summary` on its own. Each skill also accepts the same information pasted by hand, such as a policy draft or a survey analysis.

## Subagent (Cowork and Claude Code only)

`employee-comms-lead` writes the announcement and then its FAQs and manager Q&A, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install employee-comms --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install employee-comms@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `employee-comms-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `change-message`, or just ask: "Help me announce our new reporting lines".
- **Claude Code:** `/employee-comms:<skill>` followed by your notes, for example `/employee-comms:faq-writer`, or just ask.

## Disclaimer

These skills produce drafts. Rules on informing and consulting employees, notice periods for changes, layoffs and restructuring, policy acknowledgement and survey data vary by country. Review the output before sending and consult an employment lawyer where legal requirements apply.

License: MIT.
