---
name: buddy-guide
description: Prepares an onboarding buddy for one new hire from a first-week plan or team notes, and returns a guide for the buddy covering the role, weekly touchpoints for the first weeks, useful topics, boundaries such as confidentiality and not acting as the manager, and when to escalate, plus a short message introducing the buddy to the new hire. Use when the user asks to set up, brief or choose an onboarding buddy, or says things like "brief the buddy for our new hire", "what does an onboarding buddy do", "write a buddy guide" or "introduce the new starter to their buddy". Not for the manager's own tasks (manager-checklist) or the new hire's agenda (first-week).
metadata:
  department: onboarding
---

# Buddy guide

Prepare a colleague to be one new hire's onboarding buddy: a guide to the role, its touchpoints and its limits, plus a short message introducing the buddy to the new hire.

## When to use

- A new hire will have a buddy, and the buddy needs to know what to do, how often and where the role stops.
- Choosing who should be the buddy, or running a buddy scheme for the first time.
- Introducing the buddy to the new hire before or on the start date.

Not for: the manager's own onboarding actions (use `manager-checklist`), the new hire's day-by-day agenda (`first-week`), the welcome email and guide (`welcome-pack`) or goals for the first 90 days (`90-day-plan`).

## Inputs

Accept whatever the user has: the agenda from `first-week`, the guide from `welcome-pack`, team notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The new hire's role and team.
2. Work setup: on-site, hybrid or remote, and the time zones if the new hire and the buddy work far apart.
3. The buddy: already chosen (their role and team), or the user wants help choosing one.

**Optional.** Use if given; otherwise leave a visible placeholder like `[buddy name]`. Never invent names, dates, tools, budgets or company policies.

- Start date and the first-week agenda, to fit the touchpoints around its meetings.
- Team notes or the welcome pack: tools, where things live, who's who, team rituals, informal norms.
- First names of the new hire and the buddy; the manager and the HR contact by name or role (in a company without HR, whoever handles people matters).
- Buddy period and time (default: about 1–2 hours a week for the first 4–6 weeks, then lighter until about day 90).
- Who sends the introduction and how (default: the manager, by work email or team chat).
- Whether the company pays for a coffee or lunch, and the budget.
- Country, and company policies on conduct, harassment reporting or speak-up channels.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs and ask only for missing required items. Take tools, rituals and contacts from the material given; leave placeholders for the rest.
2. **Choose the buddy (only if asked).** A peer, never the manager or one of the new hire's direct reports; a similar or adjacent role; settled enough to know how things work; has the time and wants to do it; a patient, clear communicator. Avoid giving one person two new hires at once, rotate the role and recognise the effort in their workload and goals.
3. **Frame the role.** The buddy is a friendly peer guide to how things really work, the people and the unwritten rules. The buddy is not the manager, not an assessor, not HR and not a replacement for proper training. State the time and the period.
4. **Plan the touchpoints.** Default: coffee or lunch on day 1 (or a video coffee), a 10–15 minute check-in each day of week 1, a 30-minute catch-up each week until week 4–6, then fortnightly or on request until about day 90, and a wrap-up. With a `first-week` agenda, use its buddy slots or free gaps and never clash with the manager's 1:1s.
5. **Adapt to the setup.** Remote: video with camera optional, a direct chat for quick questions, touchpoints in overlapping hours, screen sharing to walk through tools. Hybrid: put day 1 and in-person touchpoints on shared office days. On-site: a walk round the workplace, facilities and introductions at people's desks.
6. **List topics and conversation starters** from the material given: tools, where to find things, who to ask for what, team rituals and informal norms (meeting habits, response times, how decisions get made).
7. **Set boundaries and escalation** as in the template. Add the jurisdiction line when the country is known (see Limits).
8. **Write the wrap-up and the introduction message.** Default sender is the manager; if the buddy sends it, rewrite it in their voice. Keep the first touchpoint as a placeholder unless it was given.
9. **List placeholders** and offer adjustments: a shorter guide, another language, a reusable version for every new hire, or the manager's side with `manager-checklist`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Buddy guide: [buddy name] for [new hire first name], [role], [team]

**Start date:** [start date] · **Buddy period:** until about [end date, around day 90] · **Time:** about [1–2] hours a week until week [4–6], then lighter
**Setup:** [on-site / hybrid / remote; time zones] · **Manager:** [manager name or role] · **HR contact:** [HR contact]

### Your role
- **You are:** a friendly peer who helps [new hire first name] find their way: how things really work, who does what and the unwritten rules.
- **You are not:** their manager, their assessor or HR. You don't set their work, judge their performance or answer questions on pay, contract or leave: point them to [manager name] or [HR contact].

### Touchpoints
| When | What | Format | Length | Focus |
|---|---|---|---|---|
| Day 1, [time] | Coffee or lunch | [in person or video] | 30–45 min | Get to know each other, first questions |
| Days 2–5 | Check-in | [desk, chat or video] | 10–15 min | Blockers, questions, how the day went |
| Weeks 2–[6] | Weekly catch-up | [format] | 30 min | Topics below, anything confusing |
| Weeks [7]–[12] | Fortnightly or on request | [format] | 15–30 min | Whatever they need |
| About day [90] | Wrap-up | [format] | 30 min | See wrap-up |

**Social plans that work for everyone:** let [new hire first name] pick the format, keep it within working hours, ask what works for them on food, timing and access (not why), don't build plans around alcohol, and make every social plan optional.

### Useful topics
- **Tools:** [tools and how the team actually uses them]
- **Where to find things:** [docs, wiki, drives, office spaces]
- **Who to ask for what:** [contacts from the welcome pack or team notes]
- **Team rituals:** [stand-ups, demos, socials]
- **Unwritten rules:** [response times, meeting habits, how decisions get made]

**Conversation starters:** What has been most confusing so far? · Who would you like me to introduce you to? · Which tool or process should I walk you through? · How is the pace feeling? · What would make next week easier?

### Boundaries
- **Confidentiality, both ways:** keep what they tell you to yourself, except the concerns in the escalation table; say so early, so you never promise secrecy you can't keep. Don't pass on what colleagues told you in confidence.
- **No gossip** and no personal information, pay or performance details about anyone.
- **No reporting on them:** tell [manager name] only logistics (for example "their access still isn't working"), never your view of their performance. If asked how they're doing, suggest the manager asks them directly.
- **Their pace and privacy:** don't probe their personal life, background or health; they decide what to share.

### When to escalate
| What you notice | What to do |
|---|---|
| A practical blocker lasting more than [a day or two]: access, equipment, unclear tasks | Tell [manager name], and let them know you did |
| Signs of isolation or overload: left out of meetings, very long hours, withdrawn | Ask how they are; encourage them to raise it with [manager name], or offer to do it with their agreement |
| A concern about conduct, harassment, discrimination, safety or wellbeing | Listen, don't investigate or judge, tell them you'll pass it on, and tell [HR contact] the same day |
| The concern involves [manager name] or [HR contact] | Use [speak-up channel or the next senior person] instead |
| Immediate risk to anyone's safety | Call the emergency services, then [HR contact] |

### Wrap-up at the end of the buddy period
- A 30-minute chat: what helped, what was missing, who else they'd like to meet, how you'll keep in touch.
- Send feedback on the buddy scheme (not on the new hire) to [manager name or HR contact].

### Choosing a buddy (only if requested)
[Criteria from step 2, applied to the colleagues the user named]

---

## Introduction message
**From:** [manager name] · **To:** [new hire first name] · **Cc:** [buddy name] · **Channel:** [work email or team chat]
**Subject:** Meet [buddy name], your onboarding buddy

Hi [new hire first name],

I'd like to introduce [buddy name], [buddy role] in [team], who will be your onboarding buddy for your first [few weeks].

[Buddy name] is your go-to person for everyday questions: tools, where to find things, who's who and how things work here. They're not your manager and won't assess your work; I'm your contact for your role and goals.

You'll meet first on [first touchpoint: day, time and place or video link]. Feel free to message [buddy name] before then on [channel].

[Sign-off]
[Sender name]

**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Inclusive language:** assume nothing about the new hire's background, age, family, culture or experience; use their first name or "they" unless the user gives pronouns.
- **Inclusive social plans:** not alcohol-centred, respectful of diets, faith and fasting, caring duties and accessibility, within working hours, and always optional.
- **Bias in choosing a buddy:** pick on the criteria, not on similarity or "someone like them"; match on a shared background only if the new hire asks. Don't always give the role to the same few people.
- **Privacy:** the buddy needs the new hire's first name, role, start date and setup, not their CV, pay, contract or health. Share an adjustment only as an action and with the new hire's agreement. Before the start date, copy the buddy only once the new hire has a work account or agrees to share their contact details.

## Limits and escalation

- The buddy is not a channel for formal complaints, performance issues or HR decisions; the guide says where those go.
- Who must be told about a harassment, discrimination or safety concern, how fast, and what protections apply depend on company policy and country. When the country is known, add one line: "Check the reporting rules for [country/region] and your company policy." Do not state legal conclusions.
- Recommend HR or an employment lawyer when a new hire raises harassment, discrimination, whistleblowing or safety concerns, especially if the company has no reporting procedure or the concern involves the manager.
- The buddy is not a counsellor: for wellbeing crises point to [employee assistance programme or support service, if any] and local health services.
