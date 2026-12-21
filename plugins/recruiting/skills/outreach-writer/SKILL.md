---
name: outreach-writer
description: Writes personalised outreach to potential candidates for one role from a role brief or job ad plus notes on the person's public profile, and returns a first message and up to two follow-ups for email or LinkedIn, plus a template for asking colleagues for referrals. Use when the user asks to write, personalise or shorten a sourcing message, InMail, cold email or follow-up to a passive candidate, or says things like "write an InMail to this engineer", "draft a cold email to a candidate", "follow up with a candidate who didn't reply" or "ask my team for referrals". Not for updates to people already in the process (candidate-updates) or the public job posting (job-ad).
metadata:
  department: recruiting
---

# Outreach writer

Write short, honest, personalised messages that give a passive candidate a real reason to reply about one open role, plus a referral request the user can send to their own team.

## When to use

- Writing a first message to someone who has not applied, by email or LinkedIn (InMail or connection note).
- Writing or shortening follow-ups to someone who did not reply.
- Asking colleagues for referrals for an open role.

Not for: people who already applied or are in interviews (use `candidate-updates`), the public posting (`job-ad`), or deciding where and whom to search (`sourcing-plan`).

## Inputs

Accept whatever the user has: the output of `role-brief`, `job-ad` or `sourcing-plan`, pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The role: title, team, location or work model, and 2–3 reasons it is worth a look (impact, problem, team, growth).
2. Who it is for: the person's current role and 1–3 professional, public details worth mentioning (work, projects, talks, writing, open-source). Suggest pasting only these details, not the whole profile.
3. Channel: email, LinkedIn InMail or LinkedIn connection note. Infer it if the user already said; otherwise ask.

**Optional.** Use if given; otherwise leave a visible placeholder like `[salary range]`. Never invent pay, company facts, names or dates.

- Sender name and role, and whether the hiring manager or a recruiter signs.
- Company name, what it does, stage and size.
- Salary range. Recommend including it: it raises reply rates and saves both sides time.
- What the user wants as a next step (short call, coffee, reading the job ad) and a link to the ad.
- Tone (default: warm, direct, peer-to-peer) and message language (default: the language the user writes in).
- For referrals: where the request goes (team chat, email, all-hands) and any referral bonus or policy the user confirms.

If the user only wants a quick draft, skip the questions and use placeholders. If no candidate details are given, write a template with `[specific detail about their work]` instead of a generic compliment.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items.
2. **Screen the personal details.** Keep only professional, public, job-relevant facts. Drop anything about appearance, photos, age, family, health, ethnicity, religion, nationality, gender, sexual orientation, political views or private life, and tell the user in one line that you left it out and why.
3. **Pick the hook.** Link one specific thing the person has done to one specific thing about the role. One hook per message; no flattery.
4. **Draft the first message.** Subject line for email. Order: why them, why this role, the honest facts (title, location or work model, salary range or placeholder), one low-effort next step, an opt-out line. Respect the channel length:
   - Email: keep under ~120 words in the body.
   - InMail: keep under ~1,000 characters (shorter performs better).
   - Connection note: keep under ~300 characters; no salary detail, just the hook and a request to connect.
5. **Draft up to two follow-ups.** Each adds something new (a different angle, team detail, the ad link), stays shorter than the last, and the final one closes the loop politely. Suggest spacing: follow-up 1 after about 4–7 days, follow-up 2 about a week later, then stop.
6. **Draft the referral request** for the user's team: what the role is, who would be a great fit in plain terms, how to refer, and a reminder to ask the person before sharing their details.
7. **Offer adjustments:** shorter, more formal or casual, another channel, another language, another candidate.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## First message · [Channel]
**Subject:** [email only: short, specific, no clickbait]

Hi [First name],
[1–2 sentences: the specific thing about their work and why it caught your eye.]
[1–2 sentences: the role, team and why it matters now.]
[Job title] · [Location / work model] · [Salary range]
[One easy next step, e.g. a 20-minute call this week or next.]
If now isn't the right time, just let me know and I won't follow up.
[Sender name], [Sender role] at [Company]

## Follow-up 1 · send after ~[4–7] days
[Shorter; one new piece of information; same opt-out.]

## Follow-up 2 · send ~1 week after follow-up 1
[Shortest; polite close: "I'll leave it here; the door stays open if things change."]

## Referral request for your team
[Role in one line · who would thrive in it · how to refer (link or contact) · [referral bonus, if any] · "Please check with the person before sharing their details."]

**Personalisation used:** [the public, professional details used, or "none: template"]
**Left out:** [personal details removed and why, or "nothing"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

For a connection note, return the note and skip the subject line. If the user asks only for follow-ups or only for the referral request, return just that section.

## Good practice

- **Honesty:** name the real role, level and company; give the salary range or a placeholder, never a vague "competitive". No fake urgency ("only 2 spots left"), no pretending to have read work you only skimmed, no promises about the outcome of the process.
- **Respect:** always include a clear opt-out and stop after the second follow-up. Never message someone who has said no.
- **Bias check:** personalise only on work. Do not infer anything from names, photos, schools used as proxies, career gaps or age signals. When the user sources from one network or profile type, suggest widening the pool (see `sourcing-plan`).
- **Inclusive wording:** gender-neutral language; avoid "rockstar", "ninja", "young and dynamic team", "digital native". Do not assume the person's pronouns, current employer satisfaction or reasons for moving.
- **Privacy:** ask the user to paste only the details the message needs; suggest leaving out contact details and anonymising when sharing drafts. Remind the user not to store more candidate data than the hiring process needs.
- **Referrals:** the referrer should ask before passing on a contact; treat referred and sourced people the same way in the process.

## Limits and escalation

- Rules on unsolicited contact and on storing candidate data (privacy notices, consent, retention, anti-spam rules for cold email) depend on jurisdiction. When the country is known, add one line: "Check local rules on contacting candidates and storing their data for [country/region] before sending." Do not state legal conclusions.
- Platform limits and terms (InMail credits, connection-note length, automation) change; the lengths above are approximate guidance, not platform facts.
- Recommend an employment or privacy lawyer, or a qualified specialist, when the user plans bulk or automated outreach, wants to scrape or buy contact data, contacts people across several countries at once, or plans to approach employees of a direct competitor who may be bound by non-solicitation or non-compete terms.
