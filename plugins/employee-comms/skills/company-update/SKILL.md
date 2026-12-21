---
name: company-update
description: Writes an internal company update for all employees from leadership notes, metrics or a list of news, and returns a full update for email or the intranet with highlights, progress, people news and asks of the team, plus a short version for team chat. Use when the user asks to write or edit a company newsletter, monthly update, CEO note or internal announcement of good news, or says things like "write this month's company update", "turn these bullet points into an all-staff email", "draft a CEO update for the team" or "make a Slack version of our newsletter". Not for announcing a new or changed policy (policy-notice) or an organisational or process change (change-message).
metadata:
  department: employee-comms
---

# Company update

Turn leadership notes, metrics or a list of news into an honest, skimmable all-staff update for email or the intranet, plus a short version for team chat, without inventing results or sharing what should stay confidential.

## When to use

- Writing a recurring weekly, monthly or quarterly update, or a one-off all-staff note, from bullet points, metrics or leadership notes.
- Sharing good news with everyone: a milestone, a launch, a big win, a team to thank.
- Editing an existing newsletter or CEO note for clarity, length, tone or honesty, or turning it into a short Slack or Teams post.

Not for: announcing a new or changed policy (use `policy-notice`), an organisational, process, tool, leadership or location change (`change-message`), or sharing survey results with employees (`survey-summary`). For the questions an update may raise, follow up with `faq-writer`.

## Inputs

Accept whatever the user has: leadership notes, bullet points, a metrics table or dashboard export, last period's update, a draft to edit, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The news to share: highlights, results, people news and anything the team needs to do.
2. Who sends it (CEO, founder or another leader, with their role) and the period it covers, or that it is a one-off.
3. Audience and channel: all staff or a subset; email, intranet or both; the chat tool for the short version.

**Optional.** Use if given; otherwise leave a visible placeholder like `[target]`. Never invent figures, names, dates or achievements.

- Goals or OKRs for the period with their targets and actual figures, and their status (on track, at risk, off track, done).
- People news (welcomes, role moves, work anniversaries, thanks) and whether each person agreed to be mentioned.
- Asks of the team, each with a deadline and a contact.
- Upcoming dates: events, deadlines, all-hands, office closures.
- Where to ask questions: channel, AMA, office hours, an anonymous option if one exists.
- Tone (default: warm and direct), length, language (default: the language the user writes in), the link to the full update.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather and screen.** Read the inputs and note what is known. Before drafting, screen the notes for two things and ask about them in the same message as any missing required items (at most 4 questions in total; group several flags into one question):
   - **News that needs its own message.** A new or changed policy (suggest `policy-notice`) or an organisational, process, tool, leadership or location change, including layoffs or restructuring (suggest `change-message`). Flag it instead of burying it in the update; at most, add a one-line pointer to the separate message.
   - **Confidential or market-sensitive content.** Revenue, profit, burn, runway, cash, valuation, budget or pay figures; customer, partner or supplier names; fundraising, acquisitions, unannounced deals or launches; legal disputes; anything about one person's employment. List each item and ask: include as is, generalise (for example "a large retail customer") or leave out. Assume the update may be forwarded outside the company.
2. **Pick the highlights.** 3–5 items that matter most to the whole company, each with what happened, why it matters and who made it happen. Spread recognition fairly across teams, roles and locations, not only the most visible functions.
3. **Report progress honestly.** For each goal show the target, where it stands and its status, exactly as given. Never invent, extrapolate or round numbers in a way that changes their meaning (18% is not "nearly 20%"); give a baseline or period for every percentage; label estimates. Show misses and bad news as plainly as wins, with what is being done about them only as given. If a status or figure is missing, use `[status]` or `[figure]`.
4. **Write people news with consent.** Welcomes (name, role, team), moves, work anniversaries and thanks only for people who agreed to be mentioned; otherwise mark `[consent to confirm]`. Leavers: a neutral line only with their agreement, never the reason they left. No health, family, pregnancy, bereavement or other personal news without the person's explicit consent. Never mention performance, disciplinary or pay matters.
5. **Make the asks clear.** Each ask is one action with a deadline, how to do it and a contact. Keep to the few that matter; if there are none, drop the section.
6. **Draft the full update** with the template below. Subject line with the headline; a 2–3 sentence opener in the sender's voice that gives the big picture, good and bad; skimmable headings; short paragraphs; acronyms and metric names explained on first use. Aim for a read of under five minutes: cut rather than cram. When editing, keep the sender's voice and list what you changed and why.
7. **Write the short version** for Slack, Teams or similar: 600 characters or 5 bullets at most, with the headline, the top highlights, the main ask and its deadline, and a link to the full update. Same consent and confidentiality rules as the full version.
8. **Check.** Every figure, name and date matches the inputs; flags are resolved or listed; wording is inclusive and accessible (see Good practice). List every placeholder and open question.
9. **Offer next steps:** an FAQ and manager Q&A for questions the update may raise (`faq-writer`), especially after bad news; a reusable template for the recurring update; another tone, length or language.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Full update

**Subject:** [Company] update · [period]: [headline]

Hi everyone,

[Opener from the sender: 2–3 sentences on the big picture this period, honest about what went well and what didn't.]

### Highlights
- **[Highlight]:** [what happened, why it matters, who made it happen]
- [3–5 in total]

### Progress on our goals
| Goal | Target | Where we are | Status |
|---|---|---|---|
| [goal as given] | [target as given] | [figure as given] | [On track / At risk / Off track / Done] |

[1–2 sentences on any miss: what happened and what we're doing about it, as given.]

### People news
- **Welcome:** [name], [role], [team]
- **New roles:** [name], now [role]
- **Anniversaries:** [name], [number] years
- **Thank you:** [person or team] for [specific contribution]

### What we need from you
- **[Action]** by **[deadline]**: [how or where]. Questions: [contact].

### Coming up
- **[Date]:** [event or deadline]

### Questions?
[Where to ask: channel, AMA, office hours or contact, and the anonymous option if there is one.]

[Sign-off]
[Sender name], [sender role]

## Short version for [chat tool]

**[Headline]**
- [Up to 5 bullets: top highlights, a key figure as given, the main ask with its deadline]

Full update: [link to full update] · Questions: [channel]

**Flags:** [confidential or market-sensitive items and what was decided; news moved to `policy-notice` or `change-message`; or "none"]
**Changes made:** [when editing: what changed and why; otherwise remove]
**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Honesty:** figures exactly as given, estimates labelled, bad news early and plain rather than buried at the end. No "record", "best ever" or "huge" unless the data shows it. Never present plans or decisions leadership has not confirmed as done.
- **Inclusive language and fair recognition:** gender-neutral wording; credit teams and individual contributors, not only leaders; include less visible work (support, operations, finance, frontline, part-time and remote people). Avoid in-jokes and cultural references not everyone shares; events and celebrations work across time zones and for remote staff, with alcohol-free options.
- **Accessibility:** clear headings, short paragraphs, plain language, descriptive link text; no key information only in images or charts; emoji sparingly and never as the only signal.
- **Privacy:** people news needs only name, role and team, with consent. Leave out birthdays, ages, photos, home life, health, pay and performance unless the person explicitly agreed to share them. No individual rankings or leaderboards unless agreed. Suggest placeholder names when sharing drafts for review.
- **Separate announcements:** a policy or organisational change hidden in a newsletter is easily missed and may not count as proper notice, so it gets its own message.

## Limits and escalation

- When the update shares employees' personal data beyond name and role, or includes financial results, add one line: "Rules on sharing employee data and financial information internally vary by country; check them for [country/region]." Do not state legal conclusions.
- Recommend review by a lawyer or qualified specialist before sending when the company is publicly listed or preparing to list and the update mentions results, deals or anything that could move the share price; when it touches fundraising, an acquisition or another transaction not yet public; when the notes mention an ongoing legal dispute, investigation or regulatory matter; or when they involve an individual's employment (dismissal, discipline, performance, leave, health). Keep individual matters out of the update and refer them to HR or an employment lawyer.
- Layoffs, restructuring or major changes to terms may carry duties to inform or consult employees first: move them to `change-message` and recommend an employment lawyer.
