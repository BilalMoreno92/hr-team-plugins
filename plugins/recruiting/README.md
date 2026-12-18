# Recruiting

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Recruiting skills for startups and SMBs that help you define roles, write inclusive job ads, plan sourcing, reach out to candidates and keep them updated. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `role-brief` | Turns a hiring request or intake notes into a role brief: purpose, level, responsibilities, must-haves, 90-day success criteria and an interview scorecard. |
| `job-ad` | Writes an inclusive, bias-checked job ad from a role brief or notes, plus a short social version and a language check. |
| `sourcing-plan` | Plans the channel mix, ready-to-paste Boolean searches and weekly outreach targets from funnel math, with a source-diversity check. |
| `outreach-writer` | Writes a personalised first message and up to two follow-ups for passive candidates (email or LinkedIn), plus a referral request for your team. |
| `candidate-updates` | Drafts status messages and rejections for candidates already in the process, one at a time or in batch, with optional criteria-based feedback. |

Typical chain: `role-brief` → `job-ad` → `sourcing-plan` → `outreach-writer`, then `candidate-updates` as the process moves. Each skill also accepts the same information pasted by hand.

## Subagent (Cowork and Claude Code only)

`recruiting-lead` runs the chain above for one role, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it. In Claude Code, ask for it by name or say something like "set up hiring for a new product designer from scratch".

## Install

- **Claude Code:** `/plugin install recruiting --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install recruiting@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `recruiting-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `role-brief`, or just ask: "Help me define this role: first sales hire, remote in Spain".
- **Claude Code:** `/recruiting:<skill>` followed by your notes, for example `/recruiting:sourcing-plan`, or just ask.

## Disclaimer

These skills produce drafts. Rules on job requirements, job ads, contacting candidates, candidate data and rejection feedback vary by country. Review the output before using it and consult an employment lawyer where legal requirements apply.

License: MIT.
