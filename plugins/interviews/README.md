# Interviews

Part of the [HR Team](https://github.com/bilalmoreno92/hr-team-plugins) marketplace. Interview skills for startups and SMBs that help you design a structured interview process, write fair questions with scoring anchors, brief your panel, clean up interview notes and run evidence-based debriefs. Every skill works on its own in Claude chat, Cowork and Claude Code.

## Skills

| Skill | What it does |
|---|---|
| `interview-plan` | Designs the interview stages for one role from a scorecard: what each stage assesses, who interviews, timing, an optional time-boxed work sample and a candidate-facing summary. |
| `question-bank` | Writes behavioural and situational questions per competency, with follow-up probes, 1–4 scoring anchors and work-sample ideas. |
| `panel-brief` | Prepares a one-page brief per interviewer: their stage, competencies, questions, scoring guidance and questions to avoid. |
| `note-cleanup` | Turns one interviewer's raw notes into structured evidence per competency, and lists any irrelevant or biased remarks it removed. |
| `debrief-summary` | Combines the panel's feedback on one candidate: evidence and ratings by competency, agreements, disagreements and open questions, without a verdict of its own. |

Typical chain: `interview-plan` → `question-bank` → `panel-brief` before the interviews; `note-cleanup` → `debrief-summary` after them. Each skill also accepts the same information pasted by hand, including a scorecard from `recruiting:role-brief`.

## Subagent (Cowork and Claude Code only)

`interviews-lead` runs the chain above for one role, stopping after each deliverable for your approval. It is optional: Claude chat ignores it, and every skill works without it.

## Install

- **Claude Code:** `/plugin install interviews --marketplace bilalmoreno92/hr-team-plugins`, or `claude plugin marketplace add bilalmoreno92/hr-team-plugins` followed by `claude plugin install interviews@hr-team`.
- **Claude app:** **Customize › Plugins › Add › Add marketplace** with `bilalmoreno92/hr-team-plugins`, or **Upload plugin** with `interviews-<version>.zip`.

## Usage

- **Claude chat or Cowork:** type `/` in the message box and pick a skill, for example `question-bank`, or just ask: "Write behavioural questions for this scorecard".
- **Claude Code:** `/interviews:<skill>` followed by your notes, for example `/interviews:debrief-summary`, or just ask.

## Disclaimer

These skills produce drafts. What interviewers may ask, how interview notes must be kept and who can request them vary by country. Review the output before using it and consult an employment lawyer where legal requirements apply.

License: MIT.
