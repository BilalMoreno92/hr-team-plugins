# Offers & Starts

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Offer-to-start skills for startups and SMBs that help you prepare and negotiate offers, track approvals, run reference checks with consent, and get everything ready for a new hire's first day. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `offer-packet` | Prepares an offer summary, an offer-call script, an offer letter draft for HR or legal review, and guidance for counter-offers with a pay equity check. Never the employment contract. |
| `approval-tracker` | Tracks hiring and offer approvals: who approves what, status, dates, blockers, next actions and reminder messages. |
| `reference-prep` | Prepares consented reference checks: consent request, referee message, job-related questions and a note template. |
| `start-checklist` | Lists dated pre-start tasks with owners: paperwork, right-to-work check, payroll, equipment, accounts and handover. |
| `day-one-plan` | Plans the logistics of the first day: timed schedule, arrival or login instructions, readiness checks and a message to the new hire. |

Typical chain: `interviews:debrief-summary` → `reference-prep` → `offer-packet` → `approval-tracker`; once the offer is accepted, `start-checklist` → `day-one-plan` → the onboarding plugin. Each skill also accepts the same information pasted by hand.

## Subagent (Cowork and Claude Code only)

`offers-and-starts-lead` runs the chain above for one hire, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install offers-and-starts --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install offers-and-starts@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `offers-and-starts-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `offer-packet`, or just ask: "Prepare me for the offer call with our chosen candidate".
- **Claude Code:** `/offers-and-starts:<skill>` followed by your notes, for example `/offers-and-starts:start-checklist`, or just ask.

## Disclaimer

These skills produce drafts. Offer letters can be legally binding, and rules on offers, pay transparency, reference checks, right-to-work checks and employment documents vary by country. Have offer letters reviewed by HR or an employment lawyer before sending, and check local requirements before the start date.

License: MIT.
