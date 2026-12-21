---
name: manager-checklist
description: Builds a checklist of the hiring manager's own onboarding actions for one new hire from before the start date to day 90, and returns dated tasks per phase: prepare the team, block time, set expectations, run 1:1s, make introductions, give early feedback and hold the 30, 60 and 90-day check-ins. Use when the user asks what a manager should do to onboard someone, or says things like "what do I need to do before my new report starts", "give me a manager onboarding checklist", "how do I onboard my first direct report" or "remind me what managers should do in the first month". Not for admin, IT, contract or payroll tasks (start-checklist) or the new hire's own agenda (first-week).
metadata:
  department: onboarding
---

# Manager checklist

Give a hiring manager a dated checklist of their own people actions for one new hire, from two weeks before the start date to day 90, so every new hire gets a deliberate, consistent start.

## When to use

- A manager has a new hire starting soon and wants to know what to do before and after day one.
- A first-time manager is onboarding their first direct report.
- A manager wants reminders and agendas for the 30, 60 and 90-day check-ins.

Not for: admin, IT, equipment, accounts, contract, payroll or right-to-work tasks (use `start-checklist` in the offers-and-starts plugin), the new hire's day-by-day agenda (`first-week`), the shared 30-60-90 plan of outcomes (`90-day-plan`), the buddy's brief (`buddy-guide`) or the welcome email and guide (`welcome-pack`).

## Inputs

Accept whatever the user has: a `start-checklist`, a `first-week` agenda, a `90-day-plan`, team notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The new hire's role and team (a role title is enough; no name needed).
2. Start date, or how many weeks are left until it.
3. Work model: on-site, hybrid or remote, and whether the manager shares the new hire's location and time zone.
4. Hours and context: full-time or part-time (which days), and whether this is the manager's first direct report.

**Optional.** Use if given; otherwise leave a visible placeholder like `[buddy]`. Never invent names, dates or policies.

- A `start-checklist` with owners and due dates, to reference rather than duplicate.
- A `first-week` agenda or `90-day-plan` draft, to align dates and check-ins.
- The buddy, key people to introduce (role titles), team size and existing rituals such as the 1:1 cadence.
- Company onboarding steps the manager owns, such as a probation review, onboarding survey or mandatory training. Use only what the user states.
- Country of employment, if probation, mandatory training or documents are involved.

If the user only wants a quick draft, skip the questions and use relative dates and placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items.
2. **Keep to people actions.** This checklist covers only the manager's own actions. Admin, IT, equipment, accounts, contract, payroll and right-to-work tasks are tracked in `start-checklist`: say so in one line. If one is pasted, do not copy its tasks; where a manager action depends on one (for example, accounts working before the day-1 welcome), cite that item's owner and due date. If none is pasted, add a single item: confirm admin and IT readiness with whoever owns them.
3. **Set the timeline.** Phases: Start − 2 weeks, Start − 1 week, Day 1, Week 1, Weeks 2–4, Day 30, Day 60, Day 90 (calendar days from the start date). With a start date, add absolute dates with weekdays, move any that fall on a weekend to the next working day, and ask the user to adjust for public holidays and leave. If less than two weeks remain, merge the pre-start items into a "This week" phase and mark the most urgent. If a `first-week` or `90-day-plan` is pasted, reuse its dates and check-ins instead of creating new ones.
4. **Fill each phase** with the core actions below, each as a `[ ]` item with a due date, a one-line "why it matters" and the related skill:
   - **Start − 2 weeks:** tell the team who is joining, in what role and why the role exists (share only what the new hire is happy to have shared); pick and brief a buddy (`buddy-guide`); block calendar time for day 1, week 1 and recurring 1:1s.
   - **Start − 1 week:** prepare the first-week agenda (`first-week`) and a 90-day plan draft (`90-day-plan`); send a personal welcome (`welcome-pack`) that says how to ask for adjustments; line up the key introductions.
   - **Day 1:** welcome them in person or on video; hold the expectations conversation (why the role exists, first priorities, how you will work together, what good looks like by day 30); ask one open question about working preferences and any adjustments that would help.
   - **Week 1:** make the introductions; hold the first 1:1 and agree its cadence; short daily check-ins; review the 90-day plan draft together.
   - **Weeks 2–4:** weekly 1:1s; feedback both ways by the end of week 2 (what is going well, one thing to adjust, what you could do better as their manager); a first small contribution; check the buddy touchpoints are happening.
   - **Day 30, 60 and 90:** hold each check-in with the agendas from step 5; add any company step the user named, such as a probation review, with its real date or a placeholder.
5. **Write the check-in agendas.** Day 30: settling in, what is clear and unclear, early progress, feedback both ways, adjust the plan. Day 60: progress against the 90-day plan, growing ownership, blockers, support needed. Day 90: review the plan, agree regular goals and the ongoing 1:1 rhythm, ask for feedback on the onboarding itself.
6. **Add warning signs.** Isolation, unclear priorities and overload, each with what to notice and what to do. Keep observations to work behaviour; never speculate about health or private life. If signs persist after acting, or performance or conduct concerns appear, the next step is to note the facts and talk to HR (see Limits and escalation).
7. **Apply variants** that fit, from the tips below the output format. Leave out the ones that do not apply.
8. **Check and offer next steps.** List placeholders, then offer the linked deliverables: `welcome-pack`, `first-week`, `90-day-plan` or `buddy-guide`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Manager onboarding checklist: [Role title], [Team]

**Start date:** [date] · **Work model:** [on-site / hybrid / remote] · **Hours:** [full-time / part-time, days] · **Buddy:** [buddy]
Admin, IT, equipment, contract and payroll tasks are tracked in `start-checklist` [owners and due dates, if pasted]. This list covers your own actions as manager.

### Start − 2 weeks ([date])
- [ ] **[Action]** · Due: [date] · Why it matters: [one line] · Use: `[skill, if any]`

### Start − 1 week ([date])
### Day 1 ([date])
### Week 1 ([dates])
### Weeks 2–4 ([dates])
### Day 30 ([date])
### Day 60 ([date])
### Day 90 ([date])
[Same item format in every phase.]

### Check-in agendas
- **Day 30:** [4–5 prompts]
- **Day 60:** [4–5 prompts]
- **Day 90:** [4–5 prompts]

### Warning signs and what to do
| Sign | What you might notice | What to do |
|---|---|---|
| Isolation | Rarely speaks in meetings or channels, little contact beyond you | Ask openly in a 1:1, check buddy touchpoints, add introductions or pairing |
| Unclear priorities | Repeats questions, works on low-priority tasks, waits for direction | Write down the top 3 priorities and what done looks like, revisit weekly |
| Overload | Long hours, missed deadlines, says yes to everything | Reprioritise together, remove or delay work, protect learning time |

### Tips for your situation
[Only the variants that apply.]

**Placeholders to fill:** [list every placeholder left, or "none"]
```

Variant tips to draw on:

- **First-time manager:** keep a shared 1:1 document the new hire can add to; write down the day-1 expectations before the conversation; ask questions before solving, and say "I don't know yet, I'll find out" when true; keep 1:1s even in busy weeks; ask your own manager or HR for a check-in on how you are doing at day 30.
- **Remote or hybrid:** agree overlap hours and response times on day 1; hold the welcome and 1:1s on video, with cameras optional for social calls; put priorities and decisions in writing; set up short virtual introductions; add short check-ins in weeks 1–2; plan an in-person meeting if it is feasible and the new hire agrees; watch for isolation more actively, as it is harder to see.
- **Part-time:** schedule the welcome, 1:1s and check-ins on their working days and expect no replies on other days; agree with them how to pace the 90-day plan to their hours and shift check-in dates only by agreement; give the same introductions, buddy and feedback as a full-time hire; rotate or record team rituals that fall on their days off.

## Good practice

- **Inclusive language:** neutral wording and role titles; refer to the new hire as they ask to be addressed.
- **Bias check:** every new hire gets the same support (introductions, buddy, 1:1s, feedback and check-ins) whatever their background, age, disability, caring duties, hours, work model or route into the company. Judge early progress against the agreed priorities and 90-day plan, not "fit", personality or similarity to you or the team.
- **Personal circumstances:** do not ask about health, family, religion, pregnancy or other private matters. Ask one open question about working preferences and adjustments, and let the new hire decide what to share.
- **Adjustments:** handle any request promptly and confidentially; share only what others need to act on it, and only with the new hire's agreement.
- **Privacy:** the checklist needs only role, team, start date, hours and work model. Use role titles or initials, and suggest anonymising before sharing it.
- **Honesty:** never invent policies, probation terms or dates; leave visible placeholders.

## Limits and escalation

- Probation, mandatory training, required documents and working-time rules depend on country and contract. When the country is known, add one line: "Check probation, mandatory training and document requirements for [country/region] and the contract before relying on these dates." Do not state legal conclusions.
- Recommend HR or an employment lawyer before acting when early performance or conduct concerns arise, the new hire discloses a disability or health condition and needs adjustments, a probation decision (confirm, extend or end) is due, or there is a complaint such as harassment, discrimination or bullying. In those cases the checklist item becomes "note the facts and contact HR or counsel"; do not draft the decision.
