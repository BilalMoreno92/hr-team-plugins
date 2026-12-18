# Recruiting

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Recruiting skills for startups and SMBs that help you define roles, write inclusive job ads, plan sourcing, reach out to candidates and keep them updated. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does | Status |
|---|---|---|
| `job-ad` | Writes an inclusive, bias-checked job ad from a role brief or notes, plus a short social version and a language check. | Available |
| `role-brief` | Defines scope, level, must-haves and success criteria for a new role. | Planned |
| `sourcing-plan` | Plans channels, search strings and outreach volume for a role. | Planned |
| `outreach-writer` | Writes personalised outreach messages and follow-ups. | Planned |
| `candidate-updates` | Drafts candidate status updates and rejections at every stage. | Planned |

## Install

- **Claude Code:** `/plugin install recruiting --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install recruiting@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `recruiting-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick `job-ad`, or just ask: "Write a job ad for a senior backend engineer, remote in Europe".
- **Claude Code:** `/recruiting:job-ad` followed by your notes, or just ask.

## Disclaimer

These skills produce drafts. Job-ad rules vary by country (pay transparency, mandatory statements, work-permit wording). Review the output before publishing and consult an employment lawyer where legal requirements apply.

License: MIT.
