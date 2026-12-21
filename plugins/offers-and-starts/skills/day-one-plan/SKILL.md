---
name: day-one-plan
description: Plans the logistics of one new hire's first day from the start checklist, location and work model, and returns a timed first-day schedule, arrival or login instructions, what to bring, equipment and access readiness checks, who greets them, lunch and breaks, and a short message to the new hire with the essentials. Use when the user asks to plan the first day or tell a starter what to expect, or says things like "plan Monday for our new starter", "what does the new hire need to know before day one", "write the first-day instructions email" or "make sure the first day runs smoothly". Not for the agenda of the whole first week (first-week) or pre-start paperwork and setup (start-checklist).
metadata:
  department: offers-and-starts
---

# Day-one plan

Plan the logistics of one new hire's first day so equipment and access work, they know exactly when and where to show up and who will meet them, and the day stays calm, light and welcoming.

## When to use

- Preparing a new starter's first day once the offer is accepted and the start date is set.
- Telling the new hire what to expect: time, place or link, who meets them and what to bring.
- Checking the day before that equipment, accounts and access are ready, with a fallback if something fails.

Not for: the new hire's agenda for days 1–5 with introductions and learning (use `first-week` in the onboarding plugin), pre-start paperwork, payroll, equipment orders and account setup (`start-checklist`), the welcome email and new-joiner guide (`welcome-pack` in the onboarding plugin) or cross-border start blockers (`start-dependencies` in the international-hiring plugin).

## Inputs

Accept whatever the user has: the output of `start-checklist`, a `welcome-pack`, office or site details, notes from the manager, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role, team, start date and who will greet the new hire (a role is enough).
2. Work model on day 1: on-site (which office or site), hybrid, remote (the new hire's time zone) or shift work (site and shift).
3. Start or first-login time, and the hours for day 1.
4. Equipment and access status: what is ready, what is pending and who owns each item, or paste the `start-checklist`.

**Optional.** Use if given; otherwise leave a visible placeholder like `[entrance and reception]`. Never invent addresses, times, names, links, documents or facilities.

- Arrival details: entrance, reception, parking, transport, step-free access, quiet space, prayer room or other facilities, only as given.
- Remote setup: how equipment arrives, login steps, the video link, the IT contact and support hours.
- Paperwork or documents the company requires on day 1, and the country of employment.
- A mandatory safety or site induction, PPE, and a dress code only if the company has one.
- Lunch plans (who, where, who pays), team rituals on day 1 and a welcome kit.
- The new hire's first name, and any adjustments they have asked for (what is needed, not why).

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From a pasted `start-checklist`, take equipment, accounts, access and owners; from a `welcome-pack`, reuse names, tools and contacts exactly as given.
2. **Set the readiness checks.** List what must work before the new hire arrives: equipment delivered and working, accounts created and tested with a test login, building access or badge, desk or workspace (locker and PPE for shift work), welcome kit, greeter confirmed with their calendar blocked, lunch booked. Give each an owner, a check time the day before and a fallback: temporary badge or escort, loaner laptop, temporary account, a phone number if the video link fails. Name who to call on the day. For remote starters, confirm delivery a few working days earlier, not the day before. Anything not ready goes at the top as a blocker.
3. **Build the timed schedule.** Logistics only, with short breaks between items and a finish on or before the normal end time:
   - arrival or first login, with about 15 minutes of slack for late transport or a slow login;
   - greeting by the named role, then a building tour or a remote setup call with IT;
   - paperwork only if the company requires it on day 1, as `[day-1 paperwork, owner]`;
   - lunch with the greeter, buddy or team, with dietary needs asked privately beforehand;
   - one block for the day-1 welcome sessions planned in `first-week`, without planning their content here;
   - a light 10–15 minute end-of-day check-in: how was today, is anything not working, what happens tomorrow.
4. **Adapt to the work model.**
   - **On-site:** entrance, reception and who comes to collect them; a tour of what they need (toilets, kitchen, exits, quiet space and any facility the user gives).
   - **Hybrid:** suggest day 1 as an office day where possible; add the home-setup steps for their first remote day.
   - **Remote:** equipment delivered before day 1, login steps in order, the first call's link with a phone fallback, all times in the new hire's time zone, cameras optional, virtual lunch optional.
   - **Shift or frontline:** shift start and site entrance, the supervisor as greeter, locker and PPE, the safety induction before any work, breaks set by the shift pattern, and paperwork and induction inside the paid shift.
5. **Write the message to the new hire.** Sent a few working days before the start by `[sender role]`, 120–200 words, plain and friendly: date and time (with time zone for remote), place or link, who will meet them, what to bring, transport, parking and accessibility as given, a contact for the day, and how to request adjustments confidentially.
   - What to bring is only what is genuinely needed. Documents appear only if the company requires them on day 1, as `[documents required on day 1]`; never ask for extra personal documents, and never ask anyone to send ID or bank details by email.
   - Mention a dress code only if the company has one; otherwise leave it out. The message assigns no tasks before day 1.
6. **Check and offer next steps.** Check every time against the start time and time zone, list blockers, placeholders and open questions, then offer the first-week agenda (`first-week` in the onboarding plugin, which can reuse this schedule), a welcome email and guide (`welcome-pack`), a shorter chat or text-message version, or another language.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Day-one plan: [Job title], [Team]

**Start:** [weekday, date] at [time, time zone] · **Work model:** [on-site / hybrid / remote / shift] · **Where:** [address and entrance, or link]
**Greeter:** [role] · **Contact on the day:** [role, work phone or channel] · **Rest of the week:** see `first-week` or [paste]
**Blockers:** [anything not ready, with owner, or "none"]

### Readiness checks: [day before, date]
| Item | Owner | Check by | Status | Fallback |
|---|---|---|---|---|
| Laptop and accessories delivered and working | [IT owner] | [time] | [Ready / Pending / Blocked] | [loaner laptop] |
| Accounts created, test login done | [IT owner] | [time] | [status] | [temporary account] |
| Building access or badge | [office owner] | [time] | [status] | [temporary badge, escort] |
| Desk or workspace [, locker, PPE] | [owner] | [time] | [status] | [fallback] |
| Welcome kit | [owner] | [time] | [status] | [hand over later] |
| Greeter confirmed, calendar blocked | [manager role] | [time] | [status] | [backup greeter role] |
| Lunch booked, dietary needs known | [owner] | [time] | [status] | [fallback] |

**If something fails on the day, call:** [role, work phone or channel]

### First-day schedule ([time zone])
| Time | What | Where or link | With | Notes |
|---|---|---|---|---|
| [time] | Arrival or first login | [entrance / link] | [greeter role] | [15 min slack] |
| [time] | Welcome and tour, or remote setup call | [place / link] | [greeter, IT role] | [what to check works] |
| [time] | Day-1 paperwork, only if required | [place / link] | [HR or office role] | [documents required on day 1] |
| [time] | Break | — | — | — |
| [time] | Welcome sessions | see `first-week` | [manager role] | [first-week, day 1] |
| [time] | Lunch | [place / video, optional] | [buddy or team] | [dietary needs asked privately] |
| [time] | End-of-day check-in (10–15 min) | [place / link] | [manager role] | How was today, anything not working, tomorrow |
| [time] | Finish | — | — | — |

### Message to the new hire (send by [date])
**Subject:** Your first day at [company]: [weekday, date]

Hi [first name],

We're looking forward to your first day on [weekday, date]. Here is everything you need.

- **When:** [time, time zone]
- **Where:** [address and entrance, or video link]; [how to get in: reception, who to ask for]
- **Who will meet you:** [greeter role, name if given]
- **What to bring:** [only what is needed, e.g. documents required on day 1]
- **Getting there:** [parking, transport, step-free access, as given]
- **Your equipment:** [remote: arrives by [date]; we'll set it up together on day 1 with [IT role]]
- **Lunch:** [plan]; tell [contact] privately about any dietary needs.
- **On the day:** if anything goes wrong, contact [role] at [work phone or channel].

If anything would help you start well (accessibility, schedule or equipment), tell [adjustments contact]. We'll keep it confidential.

[Sign-off]
[Sender name], [sender role]

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Inclusive language and accessibility:** gender-neutral wording and the name the new hire gave. Ask once, privately, whether they need any adjustments (a step-free route, a quiet space, assistive software, a later start) and record what is needed, not why. Mention a prayer room, quiet room or other facility only if the user gives it; never assume diet, religion, abilities or family situation.
- **Fairness:** remote, hybrid, part-time and shift starters get the same welcome: a named greeter, a working setup and a lunch or check-in, not just a login link.
- **Light day:** keep paperwork to what the company requires that day, leave introductions and learning to `first-week`, and finish on time.
- **Privacy:** the plan needs only the first name, role, start date and work model. Keep home address, ID numbers, bank details and health information out of the plan and the message, and collect day-1 documents through the company's secure process. Share the new hire's details with the greeter and reception only as needed, and suggest a placeholder name for drafts.
- **Honesty:** no invented addresses, times, links, perks or policies; a visible placeholder beats a confident guess.
- **No pre-start work:** the message informs and assigns nothing; setup happens on day 1, in working time.

## Limits and escalation

- Which documents a new hire must show or sign on day 1, and whether a safety induction must happen before any work, depend on jurisdiction and sector. When the country is known, add one line: "Check which documents [country/region] requires on or before the first day, and whether a safety induction must come before any work." Do not state legal conclusions.
- Recommend an employment lawyer or qualified specialist (HR, immigration, health and safety or occupational health) when the right-to-work or identity check is not complete before the start date (flag it as a blocker and confirm whether the start can go ahead), the role is safety-critical and an induction must happen before any work, the new hire is under 18, a visa or work permit restricts duties, hours or the start date, or a requested adjustment goes beyond simple logistics.
- This plan covers day 1 only and does not replace the employer's formal start process or the employment contract.
