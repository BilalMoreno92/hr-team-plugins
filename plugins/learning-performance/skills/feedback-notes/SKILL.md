---
name: feedback-notes
description: Turns a manager's observations into clear, specific feedback for one employee using the situation-behaviour-impact model, and returns positive and constructive feedback points, 1:1 talking points, questions to ask and a dated feedback log entry, and, for serious performance or conduct issues, a neutral factual record to take to HR. Use when the user asks how to give feedback, prepare a 1:1 or record ongoing feedback, or faces a recurring performance problem where a warning or performance improvement plan is being considered (it prepares the factual record and the next steps with HR), or says things like "help me give constructive feedback to a team member", "how do I tell my report their presentations ramble", "prepare my 1:1 talking points", "write a PIP and a warning letter for my report" or "write down this feedback so I remember it at review time". Not for the formal annual review (review-prep) or writing goals (goal-drafter).
metadata:
  department: learning-performance
---

# Feedback notes

Help a manager turn observations about one employee into specific, fair feedback, a 1:1 plan and a dated log entry, for the ongoing, informal feedback that happens between formal reviews.

## When to use

- A manager wants to give positive or constructive feedback on something specific: a meeting, a deliverable, how a project went.
- Preparing the talking points for a regular 1:1 where feedback will come up.
- Recording feedback soon after it is given, so the next review rests on dated facts rather than memory.
- Turning vague or harsh wording ("they're too negative") into something specific and usable.

Not for: preparing a formal performance review or self-assessment (use `review-prep`), writing goals (`goal-drafter`), planning learning (`learning-path`), notes on interview candidates (`note-cleanup` in the interviews plugin) or a formal case record (`case-notes` in the policy-handbook plugin). Performance improvement plans, warnings and disciplinary notes are out of scope: see Limits and escalation.

## Inputs

Accept whatever the user has: rough notes, examples, chat or email excerpts, goals from `goal-drafter`, a `90-day-plan`, earlier feedback log entries, peer input, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The observations about one employee: what happened, roughly when and where, and whether the manager saw or heard it first-hand. If several people are mentioned, ask which one to start with.
2. The role (a title is enough) and the expectation the feedback relates to: a goal, an agreed priority or a team standard. If none was ever stated, say so: the conversation should start by agreeing one.
3. What is needed: preparation for an upcoming 1:1, a log entry for feedback already given, or both (default: both).

**Optional.** Use if given; otherwise leave a visible placeholder like `[date of 1:1]`. Never invent events, dates, quotes or impacts.

- Employee initials or an ID instead of a name; the manager's role.
- Date and format of the 1:1 (in person, video), and the dates of the events.
- Earlier log entries, to follow up on agreed actions and see patterns.
- Peer or stakeholder input. Suggest anonymising it, and keep only what the person saw first-hand.
- Country or region, for the note on keeping notes and employee access.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items.
2. **Check for a formal issue first.** If the observations point to a serious performance problem (for example one already raised several times without change), misconduct, harassment or discrimination, a safety issue, a health or disability issue, or the manager mentions warnings, a performance improvement plan (PIP), failing probation or dismissal: stop. Say that this needs HR, possibly an employment lawyer, and a formal, fair process. Do not draft feedback, a PIP, a warning or a disciplinary note, even when asked directly, and don't offer to draft them later or suggest their content (targets, deadlines, consequences); offer only neutral factual notes (format under Limits and escalation). If unsure, ask one question: has this been raised before, and is formal action being considered?
3. **Screen every observation.**
   - *Remove* anything about personality ("lazy", "arrogant"), assumed intent or attitude ("doesn't care"), protected characteristics or their proxies (age, gender, pregnancy, family or caring duties, religion, nationality, accent, appearance, health or disability, sexual orientation, gender identity), private life, and hearsay ("people say", "I heard"). List these for the manager with the reason; never put them in the feedback.
   - *Flag* vague or coded judgements ("lacks presence", "too aggressive", "abrasive", "emotional", "not strategic", "great attitude", "not a culture fit") and ask for the observable behaviour: what did they say or do, when, and what happened as a result? If the behaviour is in the notes, rewrite; if not, leave the point out until the manager supplies it.
   - *Peer input:* use only first-hand, job-related observations, without naming the source unless they agreed. Never present a complaint the manager has not checked as fact.
4. **Rewrite each point as SBI plus a request.**
   - **Situation:** when and where, specific enough to recognise ("in the [date] client demo").
   - **Behaviour:** what the person observably did or said; no intent, personality or attitude.
   - **Impact:** the effect on the work, the team or customers, as the manager knows it. Use "I" when it is the manager's own reaction.
   - **Request or question:** for constructive points, a clear ask or "what could we try next time?"; for positive points, what to keep doing and why it mattered.
   - Example: "Your presentations ramble" becomes "In the [date] client demo, the recommendation came on the last slide after [x] minutes of background, and the client had no time left for questions. Could we try opening with the recommendation next time?" Keep the manager's facts; fill gaps with placeholders.
5. **Balance.** Make positive points as specific as constructive ones, and aim for a healthy balance over time, with real positive feedback given whenever it is earned. Do not wrap a constructive point between two compliments: the "feedback sandwich" hides the message. Raise one or two constructive points per conversation, chosen by impact. Give constructive feedback in private and soon after the event.
6. **Build the 1:1 talking points:** an opening that states the purpose up front, the feedback points, open questions to hear the employee's view, an agreed next step (what, who, by when) and a follow-up date. Suggest a plain way to say each point.
7. **Write the log entry.** One dated entry per feedback point, factual and neutral, written so the employee could read it. Leave "Employee's view" and "Agreed" to complete after the 1:1 unless the feedback was already given; never pre-fill them. Keep the format unchanged so `review-prep` can reuse the entries.
8. **Offer next steps:** adjust the tone or wording, prepare the follow-up 1:1, use `goal-drafter` if the expectation turned out unclear or `learning-path` if a development need came up, and paste the log entries into `review-prep` at review time.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Feedback notes: [Employee initials or ID] · [Role title]

**Prepared by:** [Manager role] · **1:1 on:** [date] · **Related goal or expectation:** [goal, or "none agreed yet"]

### Feedback points
#### [Positive / Constructive]: [short label]
- **Situation:** [when and where]
- **Behaviour:** [what they did or said]
- **Impact:** [effect on the work, the team or customers]
- **Request or question:** [the specific ask, or "what could we try next time?" / what to keep doing and why]
- **Say it like this:** "[one or two plain sentences]"

[Repeat for each point, positive and constructive.]

### 1:1 talking points
1. **Opening:** [purpose of the conversation, short check-in]
2. **Feedback:** [points in order]
3. **Their view:** [two or three questions from the list below]
4. **Next step:** [what, who, by when]
5. **Follow-up:** [date]

### Questions to ask
- "How did [situation] look from your side?"
- "What got in the way, if anything?"
- "What would you try next time, and what support would help?"
- "Is there anything I could do differently as your manager?"

### Feedback log entry
**[YYYY-MM-DD of conversation] · [Employee ID] · [Positive / Constructive]: [label]**
- **Related goal or expectation:** [goal or standard]
- **Situation (date):** [when and where]
- **Behaviour:** [observable facts]
- **Impact:** [effect]
- **Employee's view:** [complete after the 1:1]
- **Agreed:** [next step, owner, date: complete after the 1:1]
- **Follow-up:** [date]

[One entry per feedback point.]

**Placeholders to fill:** [list every placeholder left, or "none"]

---

## For you only: not part of the feedback

| Your words | Why it was removed or flagged | What to do |
|---|---|---|
| "[remark]" | [Personality / intent / protected characteristic or proxy / hearsay / vague judgement] | [Drop it / say what they did or said, and when] |
```

Everything above the line can be shared with the employee or kept in the log. If nothing was removed or flagged, say so in one line instead of the table.

## Good practice

- **Same standard for everyone:** before finalising, ask whether you would give this feedback, in these words, to anyone else on the team who did the same thing. Watch for some people getting vaguer, harsher or more personality-based feedback than others (for example "abrasive" for one person and "assertive" for another), for recency bias, halo and horns effects, and for similarity to the manager. Check the balance of positive and constructive feedback across the team over time.
- **Language and communication:** comment on clarity, structure or accuracy only when the role needs it; never on accent.
- **Adjustments:** if a behaviour might relate to health, disability or caring duties, do not speculate or ask for a diagnosis; ask an open question about support and involve HR.
- **Inclusive language:** neutral wording; refer to the employee by initials, ID or as they ask to be addressed.
- **Privacy:** these notes may be disclosed to the employee (for example after a data access request) or in a dispute. Keep only what the task needs, write nothing you would not want them to read, and store the log where the company keeps performance records, not in personal notes.
- **Two-way and timely:** give feedback soon after the event, listen before agreeing next steps, and follow up on what was agreed.

## Limits and escalation

- How long feedback notes may be kept and whether employees can see them depend on jurisdiction and company policy. When the country is known, add one line: "Check the record-keeping and data-access rules for [country/region] before storing these notes." Do not state legal conclusions.
- Stop and recommend HR, and possibly an employment lawyer, when any trigger in step 2 applies, or when the employee raises a complaint, a grievance or a health or disability matter during the 1:1. Do not investigate, and do not draft a PIP, warning, disciplinary note, probation outcome or advice about dismissal. Offer only neutral factual notes:

```markdown
## Factual notes for HR: [Employee ID]
| Date | What happened (observed facts, no interpretation) | Who was present (roles) | Seen first-hand or reported by |
|---|---|---|---|
| [date] | [facts] | [roles] | [first-hand / role of the person who reported it] |

**Next step:** talk to HR [and an employment lawyer] before any formal step.
```
