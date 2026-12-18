# Learning & Performance

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Learning and performance skills for startups and SMBs that help you map skills gaps, plan learning, write goals, give ongoing feedback and prepare fair, evidence-based performance reviews. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `skills-gap` | Compares the skills a role or team needs with the skills people have, and returns a skills matrix, ranked gaps and options to close them. |
| `learning-path` | Builds a sequenced learning plan for a person or team: on-the-job practice, mentoring, peer learning and courses, with milestones. |
| `goal-drafter` | Drafts 3–5 performance goals and one development goal, SMART by default or as OKRs, with measures and check-ins. |
| `review-prep` | Prepares a performance review or self-assessment with evidence per goal and competency and talking points, without proposing a rating. |
| `feedback-notes` | Turns observations into specific situation-behaviour-impact feedback, 1:1 talking points and a dated feedback log entry. |

Typical chains: `skills-gap` → `learning-path` for development; `goal-drafter` → `feedback-notes` → `review-prep` for performance. Each skill also accepts the same information pasted by hand, such as a role brief or a 30-60-90 day plan.

## Subagent (Cowork and Claude Code only)

`learning-performance-lead` runs these chains for one person or team, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install learning-performance --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install learning-performance@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `learning-performance-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `goal-drafter`, or just ask: "Turn these priorities into SMART goals for my team member".
- **Claude Code:** `/learning-performance:<skill>` followed by your notes, for example `/learning-performance:review-prep`, or just ask.

## Disclaimer

These skills produce drafts. Performance management, formal improvement processes, training obligations and employee data rules vary by country and contract. Review the output before using it and consult an employment lawyer before any formal performance or disciplinary step.

License: MIT.
