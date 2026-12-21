---
name: first-week
description: Builds the first-week agenda for one new hire from a role brief, welcome pack or team notes, and returns a day-by-day plan for days 1 to 5 with meetings, introductions, setup, learning, a small first contribution and end-of-day check-ins, adapted to on-site, hybrid or remote work. Use when the user asks to plan, schedule or structure a new starter's first week, or says things like "plan the first week for our new engineer", "what should a new hire do in their first five days", "build an onboarding schedule for week one" or "who should the new person meet first". Not for first-day logistics such as equipment and access (day-one-plan) or the longer ramp-up (90-day-plan).
metadata:
  department: onboarding
---

# First week

Plan one new hire's first five working days so they feel welcome, meet the people who matter most for their role, learn the essentials at a humane pace and finish one small, real piece of work by day 5.

## When to use

- Planning the day-by-day agenda for a new starter's first week, from a role brief, welcome pack or team notes.
- Deciding who the new hire should meet first, and in what order.
- Adapting a first week to remote, hybrid or on-site work, part-time hours or a short week.

Not for: first-day logistics such as equipment, accounts, building access or paperwork (use `day-one-plan` in the offers-and-starts plugin), the 30-60-90 day ramp-up (`90-day-plan`), the welcome email and guide (`welcome-pack`), the manager's own task list (`manager-checklist`) or briefing the buddy (`buddy-guide`).

## Inputs

Accept whatever the user has: a `role-brief` (or just its success criteria and key collaborators), a `welcome-pack`, a `day-one-plan`, team notes, an old onboarding schedule, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role title, team and level, and who the manager is (a role title is enough).
2. Work model and schedule: on-site, hybrid (which days in the office) or remote; working days and hours if not full-time; time zones if the team is distributed.
3. Key people: the manager, the buddy if there is one, and the 4–8 most important collaborators by role.
4. A small first task the new hire could finish in week 1, or the role's main responsibilities so you can propose one.

**Optional.** Use if given; otherwise leave a visible placeholder like `[team stand-up time]`. Never invent names, dates, meeting times, tools or company facts.

- Start date and weekday, and any public holiday or day off in the first week.
- Existing team rituals (stand-ups, planning, all-hands, socials) and roughly when they happen.
- Tools and documents the new hire will use, for walkthroughs and the reading list.
- First-day logistics from `day-one-plan`, or a note on who handles them.
- Mandatory training the company already runs in the first days, and the country of employment.
- Adjustments the new hire has asked for: only what the schedule must accommodate, never medical details.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. Reuse the role brief's key collaborators and 30-day success criteria, and the `welcome-pack`'s names for tools, documents and contacts, exactly as given.
2. **Set the frame.** "Days 1 to 5" means the first five working days: for part-time or compressed schedules, spread the plan over the new hire's real working days and say so. Cap scheduled sessions at 3 on day 1 and 4 on later days, keep at least one 90-minute protected block a day with nothing booked, leave breaks between sessions and end on time. Remote: keep live sessions inside overlapping hours and prefer async when overlap is short. Hybrid: suggest day 1 as an office day where possible, and put the manager welcome, first buddy meeting and team introduction on office days.
3. **Day 1: welcome, not logistics.** Open with one line: "First-day logistics: see `day-one-plan` or [paste]". Do not plan equipment, building access or account creation here. Plan a manager welcome (the week's goals, how you will work together, what good looks like in week 1), the first buddy meeting, a team introduction, a light orientation and an end-of-day check-in.
4. **Prioritise introductions.** Rank collaborators by how much the role depends on them: daily collaborators first (days 1–2), cross-functional partners next (days 3–4), leadership and the wider company later or async. Give each a purpose and one suggested question. Hold no more than 2–3 introductions a day; for remote teams, add a short written intro in the team channel and 20–30 minute video chats.
5. **Plan walkthroughs and learning.** Setup in this plan means tool walkthroughs: how the team actually uses each tool, led by someone who uses it daily, assuming accounts and equipment already work. Build a reading and learning list of 5–7 items, each with why it matters and a time estimate, spread across the week and read in protected time.
6. **Choose the first contribution.** Small, safe and real: about 1–2 days of work, low risk if it goes wrong, reviewed by the buddy or a teammate, and useful to someone (for example fix a document, a small bug or a FAQ entry, or draft a reply for review). Start it on day 3; finish and share it on day 4 or 5. It is a learning step, not a test.
7. **Add check-ins and the wrap-up.** A 10–15 minute end-of-day check-in each day, alternating manager and buddy, with three questions: what went well, what is unclear, what you need for tomorrow (written check-ins work for remote teams). On day 5, a 30–45 minute week-1 wrap-up with the manager: review the week and the checklist, ask for feedback on the onboarding itself, and preview next week and the 90-day plan.
8. **Slot fixed items.** Add existing team rituals, and any mandatory training the user names as `[mandatory training: name, owner]`. Never decide which training is required.
9. **Check and offer next steps.** Check the meeting cap, protected time, adjustments and time zones, list open questions and placeholders, then offer to brief the buddy (`buddy-guide`) or draft the 30-60-90 day plan (`90-day-plan`).

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## First week: [Job title], [Team]

**Start date:** [start date] · **Work model:** [on-site / hybrid, office days / remote, time zone] · **Working days and hours:** [days, hours]
**Manager:** [Manager role] · **Buddy:** [buddy name or role] · **First-day logistics:** see `day-one-plan` or [paste]

### Goals for the week
- Feel welcome and know who to ask for what.
- Understand [the team's purpose, main tools and how work flows].
- Finish and share one small first contribution: [task].

### Day 1: Welcome and orientation
| When | Item | Purpose | Owner | Format |
|---|---|---|---|---|
| [Morning] | Welcome with the manager | Goals for the week, how we'll work together | Manager | [In person / video] |
| [Late morning] | Meet your buddy | Who to ask, how a normal day works | [Buddy] | [Coffee / video] |
| [Afternoon] | Team introduction | Faces, roles, what the team is working on | [Team lead role] | [In person / video] |
| [Afternoon] | Protected time | Read the welcome guide, explore at own pace | New hire | — |
| [End of day] | Check-in (15 min) | What went well, what's unclear, what you need tomorrow | Manager | [Live / written] |

### Day 2: Team, tools and how work flows
[Same table: at most 4 sessions, one protected block, end-of-day check-in.]

### Day 3: Key partners, first contribution starts
[Same table.]

### Day 4: Deeper learning, first contribution continues
[Same table.]

### Day 5: First contribution shared, week-1 wrap-up
[Same table, ending with the 30–45 minute wrap-up with the manager.]

### Introductions, in priority order
| # | Who (role) | Why they matter for this role | Suggested question | Day | Format |
|---|---|---|---|---|---|
| 1 | [Role] | [Reason] | [Question] | [Day] | [In person / video / async] |

### Reading and learning list
| Item | Why it matters | Time | Day |
|---|---|---|---|
| [Document, demo or course] | [Reason] | [minutes] | [Day] |

### First contribution
**Task:** [task] · **Why it is safe:** [reason] · **Paired with / reviewed by:** [role] · **Done when:** [result]

### By the end of week 1, the new hire
- [ ] Knows their manager, buddy and closest collaborators, and how to reach them.
- [ ] Understands the team's goals and how their role contributes.
- [ ] Can find and use [main tools] for everyday work.
- [ ] Has finished and shared the first contribution.
- [ ] Knows the plan for next week and has given feedback on week 1.

**Schedule notes:** [meeting cap, protected time, time zones, adjustments]
**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

Keep the introductions table and the checklist self-contained so they can be pasted straight into `buddy-guide` or `90-day-plan`.

## Good practice

- **Inclusive language and accessibility:** ask once whether the new hire needs any adjustments, share the agenda before day 1, offer captions and recordings for key sessions, and keep socials inside working hours, not built around alcohol, with dietary needs covered and cameras optional on video.
- **Respect commitments:** schedule around religious observance, caring responsibilities and part-time days; no evening or weekend events in week 1.
- **Fairness:** every new hire in the role gets the same core week, the same introductions and the same buddy time, whatever their background or work model; remote and part-time starters should not miss the informal introductions office staff get.
- **Pace:** one main theme per day, protected time daily and a light day 1; a first week made only of meetings teaches little.
- **Privacy:** planning needs no personal data beyond a first name, if any. Record adjustments as what the schedule needs, not why, and share the new hire's personal details in introductions only with their consent.

## Limits and escalation

- Mandatory first-days training (for example health and safety, fire safety, data protection or a role-specific safety induction) and working-time and break rules depend on jurisdiction and sector. When the country is known, add one line: "Check which mandatory training and working-time rules apply in [country/region] before finalising this plan." Do not state legal conclusions.
- Recommend an employment lawyer or qualified specialist (HR, occupational health or health and safety) when the new hire needs adjustments beyond simple scheduling, the role is safety-critical or regulated and training must happen before any work, the new hire is under 18, a visa or work permit restricts duties or hours, or the first week includes unpaid days or a trial period.
- The first week is for settling in, not assessment: keep probation reviews and performance feedback out of this plan.
