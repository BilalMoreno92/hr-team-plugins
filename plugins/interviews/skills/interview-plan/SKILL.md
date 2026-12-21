---
name: interview-plan
description: Designs a structured interview process for one role from a role brief or scorecard, and returns the stages, what each stage assesses, who interviews, timing, an optional time-boxed work sample and a candidate-facing summary of the process. Use when the user asks to design, structure, shorten or fix an interview process or loop, or says things like "plan the interview stages for this role", "how many interview rounds should we do", "design an interview loop from this scorecard" or "should we add a take-home task". Not for writing the questions (question-bank) or briefing individual interviewers (panel-brief).
metadata:
  department: interviews
---

# Interview plan

Design a lean, structured interview process for one role, so every competency on the scorecard is assessed once or twice, by the right people, in a time candidates can reasonably give.

## When to use

- Designing the interview stages for a new role from a role brief or scorecard.
- Shortening, restructuring or fixing an existing process that is too long, repetitive or inconsistent.
- Deciding whether to add a work sample or take-home task, and how to keep it fair.

Not for: writing interview questions and scoring anchors (use `question-bank`), briefing individual interviewers (`panel-brief`), or defining the role and its scorecard from scratch (`role-brief` in the recruiting plugin).

## Inputs

Accept whatever the user has: the output of `role-brief` (brief plus scorecard), a pasted scorecard, a job ad, an existing interview process to fix, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role title, team and level.
2. The scorecard competencies, or failing that the main responsibilities and must-haves.
3. Who can interview: role titles and roughly how many people (no names needed).
4. Constraints: hiring deadline, remote or on-site interviews, and any stage that is already fixed.

**Optional.** Use if given; otherwise leave a visible placeholder like `[adjustments contact]`. Never invent dates, pay, policies or names.

- The current process, if the user wants it fixed rather than designed from scratch.
- Whether a work sample is wanted, and whether there is budget to pay for longer tasks.
- Expected number of candidates per stage, company size and stage.
- Country of employment, if testing, checks or recording interviews are involved.

If no scorecard is given, derive 4–6 competencies from the responsibilities and must-haves, mark them **provisional** and ask the hiring manager to confirm them before interviews start. If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. Keep `role-brief` competency names exactly as given so `question-bank` and `panel-brief` can match them.
2. **Review any existing process.** List its stages and flag those that repeat the same competency, assess nothing on the scorecard, or add candidate time without new evidence.
3. **Design the stages.** Aim for 3–5 stages including the screen, sized for a startup or SMB: fewer for junior or high-volume roles, at most one extra for senior or leadership roles. Typical shape: screen → skills or experience interview → optional work sample or live exercise → final conversation on collaboration and ways of working. Run the same stages in the same order for every candidate at that stage.
4. **Map competencies to stages.** Every competency is assessed in at least one stage; key competencies in two stages by different interviewers; no competency in every stage; no stage without at least one competency. If a stage exists only to meet a founder or sell the role, give it a competency or move it outside the scored process and say so.
5. **Assign interviewers.** Use role titles, not names. Recommend trained, structured interviewers, a diverse panel where possible without overloading the same people, at least one interviewer other than the hiring manager, and no more than 4–5 interviewers in total.
6. **Decide on a work sample.** Include one only if it assesses a scorecard competency the interviews cannot assess well. Keep it to 2–3 hours of candidate time at most, or offer a live session of 60–90 minutes instead. Use a fictional or already-solved problem, never real company work used for free. Recommend paying candidates for long tasks. State how it will be scored (against the scorecard's 1–4 scale), give the same brief and time to everyone, offer an alternative for candidates who cannot do it, and set it only for shortlisted candidates.
7. **Set timing.** Duration per stage, total candidate time, a target timeline from first screen to decision (for example 2–3 weeks, adjusted to the user's deadline), a deadline for interviewers to submit scores independently, and when the debrief happens.
8. **Write the candidate-facing summary.** Plain language: each stage, its format and length, what it covers, how to prepare, when to expect news, and how to request reasonable adjustments.
9. **Check and offer next steps.** Confirm coverage, list placeholders and open questions, then offer to write questions per stage (`question-bank`) or brief each interviewer (`panel-brief`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Interview plan: [Job title]

**Team:** [Team] · **Level:** [Level] · **Hiring manager:** [Manager role] · **Target decision date:** [date]

### Competencies
| Competency | Source |
|---|---|
| [Competency] | [Scorecard / provisional, to confirm] |

### Stages
| # | Stage | Purpose | Competencies assessed | Interviewer(s) | Format | Duration |
|---|---|---|---|---|---|---|
| 1 | [Screen] | [What this stage decides] | [Competencies] | [Role titles] | [Video / phone / on-site] | [minutes] |

**Total candidate time:** [hours, including any work sample]

### Coverage matrix
| Competency | Stage 1 | Stage 2 | Stage 3 | Stage 4 |
|---|---|---|---|---|
| [Competency] | ✓ | | ✓ | |

### Work sample
[Task summary, competency it assesses, time limit or live format, scoring criteria, alternative option, payment recommendation. Or: "Not recommended: [reason]".]

### Timeline
- **First screen to decision:** [target, e.g. 2–3 weeks]
- **Scores submitted independently:** [within X hours of each interview]
- **Debrief:** [when, who attends]

### Changes to the current process
[What was removed, merged or added and why, or "new process".]

## Candidate-facing summary
**Our interview process for [Job title]**
[Each stage: name, format, length, what we'll talk about, how to prepare.]
We aim to give you a decision within [timeline]. If you need any adjustments to take part fully (for example extra time, a different format or accessibility support), contact [adjustments contact]. We'll treat your request confidentially.

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

Keep the stage table and coverage matrix self-contained so they can be pasted straight into `question-bank` or `panel-brief`.

## Good practice

- **Inclusive language:** neutral, plain wording in the candidate summary; no jargon, no gender- or age-coded words.
- **Bias check:** same stages, order and scoring for every candidate, including referrals and internal applicants; no "culture fit" or "would I have a beer with them" stages; interviewers score independently before the debrief.
- **Accessibility:** share the format in advance, avoid timed tests unless speed is part of the job, and offer adjustments proactively, not only on request.
- **Candidate experience:** cut stages that add time without new evidence; every extra round costs candidates, often those with caring duties or current jobs.
- **Privacy:** planning the process needs no candidate personal data. Leave candidate names out entirely.

## Limits and escalation

- Rules on assessment methods, recording interviews, candidate data and work trials depend on jurisdiction. When the country is known, add one line: "Check that this process is lawful in [country/region] before using it." Do not state legal conclusions.
- Recommend an employment lawyer or qualified specialist before adding psychometric, personality or cognitive tests; background, credit or criminal-record checks; AI or automated assessment, screening or video-analysis tools; recorded interviews; unpaid trial shifts; or any assessment that may disadvantage disabled candidates or other protected groups.
