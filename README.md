# HR Team: a complete HR department as Claude plugins

**HR Team** is a public plugin marketplace that gives Claude a full HR team for startups and SMBs: **10 departments**, each one a plugin with **5 standalone skills** and an optional **subagent** that chains them for longer jobs.

The skills work in **Claude chat, Cowork and Claude Code**. They produce drafts with clear placeholders, use inclusive language, keep employee data to a minimum and flag when you need a lawyer or specialist.

> **Status:** latest release [v0.1.2](https://github.com/bilalmoreno92/hr-team-plugins/releases/latest), which adds an eval suite for every department and the skill fixes it led to. All ten departments are available, each with 5 skills and an optional `<department>-lead` subagent (plugins at v0.1.2; `recruiting` v0.2.2). Tested in Claude Code, Claude chat and Cowork, and every skill passes its evals. See [PLAN.md](PLAN.md) for open questions.

## Departments and skills

| # | Plugin | Skills | Status |
|---|---|---|---|
| 1 | <img src="plugins/recruiting/.claude-plugin/icon.png" width="32" alt=""> `recruiting` | `role-brief`, `job-ad`, `sourcing-plan`, `outreach-writer`, `candidate-updates` | Available |
| 2 | <img src="plugins/interviews/.claude-plugin/icon.png" width="32" alt=""> `interviews` | `interview-plan`, `question-bank`, `panel-brief`, `note-cleanup`, `debrief-summary` | Available |
| 3 | <img src="plugins/onboarding/.claude-plugin/icon.png" width="32" alt=""> `onboarding` | `welcome-pack`, `first-week`, `90-day-plan`, `manager-checklist`, `buddy-guide` | Available |
| 4 | <img src="plugins/employee-comms/.claude-plugin/icon.png" width="32" alt=""> `employee-comms` | `company-update`, `policy-notice`, `faq-writer`, `change-message`, `survey-summary` | Available |
| 5 | <img src="plugins/learning-performance/.claude-plugin/icon.png" width="32" alt=""> `learning-performance` | `skills-gap`, `learning-path`, `goal-drafter`, `review-prep`, `feedback-notes` | Available |
| 6 | <img src="plugins/workforce-planning/.claude-plugin/icon.png" width="32" alt=""> `workforce-planning` | `headcount-plan`, `capacity-check`, `org-mapper`, `budget-note`, `req-builder` | Available |
| 7 | <img src="plugins/people-reporting/.claude-plugin/icon.png" width="32" alt=""> `people-reporting` | `hr-dashboard`, `hiring-report`, `attrition-review`, `pulse-analysis`, `board-summary` | Available |
| 8 | <img src="plugins/offers-and-starts/.claude-plugin/icon.png" width="32" alt=""> `offers-and-starts` | `offer-packet`, `approval-tracker`, `reference-prep`, `start-checklist`, `day-one-plan` | Available |
| 9 | <img src="plugins/policy-handbook/.claude-plugin/icon.png" width="32" alt=""> `policy-handbook` | `policy-draft`, `handbook-update`, `leave-guide`, `counsel-flags`, `case-notes` | Available |
| 10 | <img src="plugins/international-hiring/.claude-plugin/icon.png" width="32" alt=""> `international-hiring` | `location-brief`, `start-dependencies`, `relocation-plan`, `visa-questions`, `counsel-brief` | Available |

Each department also has an optional `<department>-lead` subagent that chains its five skills.

## Install in the Claude app (web or desktop: chat and Cowork)

**Option A: add the marketplace (recommended, gets updates)**

1. Open **Customize › Plugins** (<https://claude.ai/customize/plugins>).
2. Select **Add › Add marketplace**.
3. Enter `bilalmoreno92/hr-team-plugins` (or `https://github.com/bilalmoreno92/hr-team-plugins`).
4. Install the departments you want from the marketplace list.

**Option B: upload a single plugin**

1. Get the plugin zip, for example `recruiting-0.2.2.zip`, from the [latest release](https://github.com/bilalmoreno92/hr-team-plugins/releases/latest) or build it yourself (see [Packaging](#packaging)).
2. Open **Customize › Plugins › Add › Upload plugin** and select the zip.

Uploaded plugins don't update on their own. Upload the new zip to update.

## Install in Claude Code

```bash
claude plugin marketplace add bilalmoreno92/hr-team-plugins
claude plugin install recruiting@hr-team
```

You can do the same inside a session with `/plugin marketplace add bilalmoreno92/hr-team-plugins` and `/plugin install recruiting@hr-team`. Install only the departments you need, for example `claude plugin install onboarding@hr-team`.

## How to use it

**In Claude chat and Cowork**, type `/` in the message box and pick a skill (the menu shows the plugin name next to it). You can also open the **+** menu › Plugins, or simply describe what you need and Claude picks the matching skill:

> Write a job ad for a senior backend engineer, remote in Europe, salary 70–85k EUR.

**In Claude Code**, call a skill as `/<plugin>:<skill>`:

```text
/recruiting:job-ad Product designer, hybrid in Madrid, 3 days in office. Must have: Figma, design systems, B2B SaaS.
```

Or just ask in plain language and Claude chooses the skill.

Every skill works with what you give it. If something essential is missing it asks (at most a few questions); otherwise it leaves visible `[placeholders]` instead of inventing facts. Each skill accepts the output of the previous one in the chain, or the same information pasted by hand.

## Compatibility

| Component | Claude chat | Cowork | Claude Code |
|---|---|---|---|
| Skills (`skills/<name>/SKILL.md`) | ✅ | ✅ | ✅ |
| Subagents (`agents/*.md`) | ❌ Ignored | ✅ | ✅ |
| Hooks | Not used in this project | — | — |

The skills hold all the value. The subagents only chain a department's skills for long jobs, so every plugin is fully useful in chat.

> **Team and Enterprise accounts:** an organization Owner can turn off plugins, specific plugins or self-added marketplaces. If you don't see **Add marketplace** or **Upload plugin**, or a plugin is unavailable, ask your admin to allow it. Adding the marketplace and uploading a plugin also work on a free account; Cowork requires a paid plan.

## Updating

- **Claude app:** on the marketplace's page, use **Check for updates**, or turn on **Sync automatically**.
- **Claude Code:** run `claude plugin marketplace update hr-team`, then `claude plugin update recruiting@hr-team`. To update automatically, open `/plugin`, go to **Marketplaces** and turn on auto-update for `hr-team`.

## Packaging

Requires Python 3.9 or later (standard library only).

```bash
python scripts/validate_all.py               # validate the whole repo
python scripts/package_plugin.py recruiting  # writes dist/recruiting-<version>.zip
python scripts/package_plugin.py --all       # every plugin
python scripts/run_evals.py recruiting       # eval suite in evals/recruiting (signed-in claude CLI; uses your plan)
```

**Releases:** pushing a tag such as `v0.1.0` runs [`.github/workflows/release.yml`](.github/workflows/release.yml), which validates the repo, builds every plugin zip and attaches them to a GitHub Release.

## Contributing

Contributions are welcome. Read [CLAUDE.md](CLAUDE.md) for the conventions and use the templates in [`templates/`](templates/).

1. One skill or one department per pull request.
2. Every skill must work standalone in chat, Cowork and Claude Code, with no dependency on a subagent or Claude Code-only tools.
3. Use only portable frontmatter keys (`name`, `description`, `metadata`) and write in English.
4. Bump `version` in the plugin's `plugin.json`.
5. Run `python scripts/validate_all.py` and make sure it passes. If you changed a skill, run that department's evals with `python scripts/run_evals.py <department>`.

## Disclaimer

These skills help you draft and organize HR work. **They are not legal advice.** The skills on policies, legal flags, visas, relocation and international hiring in particular **do not replace professional advice** from an employment lawyer, immigration specialist or tax advisor. Employment law differs by country and region and changes often. Always check the output against local law and your own policies before acting on it.

## License

[MIT](LICENSE) © 2026 bilalmoreno92
