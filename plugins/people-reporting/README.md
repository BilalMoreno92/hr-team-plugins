# People Reporting

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. People reporting skills for startups and SMBs that help you report on hiring, understand attrition, analyse pulse surveys, keep an HR dashboard and write the people section of your board update. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `hiring-report` | Turns pipeline data into funnel metrics by stage and role, bottlenecks, source effectiveness and recommendations. |
| `attrition-review` | Calculates attrition and retention with clear definitions, finds patterns by team, tenure and reason, and summarises exit themes. |
| `pulse-analysis` | Analyses pulse or engagement survey results for HR and leaders: scores, changes, group differences, comment themes and priorities. |
| `hr-dashboard` | Builds a one-page recurring dashboard of key people metrics with definitions, trends, status and commentary. |
| `board-summary` | Writes the people section of a board or investor update: key metrics, progress, risks and decisions asked. |

Typical chain: `hiring-report`, `attrition-review` and `pulse-analysis` → `hr-dashboard` → `board-summary`. Each skill also accepts the same information pasted by hand, such as an ATS or HRIS export summary.

All skills show results in Markdown tables with metric definitions and commentary, never report groups smaller than a minimum size (5 by default) and use diversity data only when you provide it already aggregated.

## Subagent (Cowork and Claude Code only)

`people-reporting-lead` runs the chain above for one reporting period, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install people-reporting --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install people-reporting@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `people-reporting-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `attrition-review`, or just ask: "Why are people leaving? Here's our leaver data for the year".
- **Claude Code:** `/people-reporting:<skill>` followed by your data, for example `/people-reporting:hr-dashboard`, or just ask.

## Disclaimer

These skills produce drafts from the data you provide. Rules on processing employee data, especially health, diversity and other sensitive data, vary by country. Share aggregated data where you can, check the figures before publishing and consult a data-protection or employment specialist where legal requirements apply.

License: MIT.
