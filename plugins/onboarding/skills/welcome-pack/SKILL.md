---
name: welcome-pack
description: Writes a welcome pack for one new hire from offer details, team notes or a first-day plan, and returns a pre-start welcome email from the manager or a founder plus a welcome guide covering the company, the team, who's who, tools, a glossary, FAQs and who to ask for what. Use when the user asks to welcome a new starter, write a welcome email or build a new-joiner guide, or says things like "write a welcome email for our new designer", "put together a welcome guide for new hires", "what should new joiners know before they start" or "create a who's who for the team". Not for first-day logistics (day-one-plan) or the new hire's first-week agenda (first-week).
metadata:
  department: onboarding
---

# Welcome pack

Write a warm pre-start welcome email and a reusable welcome guide for one new hire, so they arrive knowing what they will work on, who is who and who to ask, without the pack promising anything the company has not confirmed.

## When to use

- Welcoming a new starter before their first day with a short, personal email from their manager or a founder.
- Building or refreshing a new-joiner guide: company in brief, how we work, who's who, tools, glossary, FAQs.
- Turning a handbook, careers page or scattered notes into one guide that can be reused for future hires.

Not for: first-day logistics such as equipment delivery, building access or the first-day schedule (use `day-one-plan` in the offers-and-starts plugin), the new hire's agenda for days 1–5 (`first-week`), the manager's own onboarding tasks (`manager-checklist`) or briefing an onboarding buddy (`buddy-guide`).

## Inputs

Accept whatever the user has: offer details, the output of `day-one-plan`, a `role-brief` from the recruiting plugin, an existing handbook, onboarding doc or careers page, team notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Role, team and what the new hire will work on first (a sentence or two is enough).
2. Who signs the email: the manager (default) or a founder, with their role.
3. Company basics: what the company does, roughly its stage and size, and the work model (remote, hybrid or on-site).
4. The people the new hire will meet first and work with most, by role.

**Optional.** Use if given; otherwise leave a visible placeholder like `[pay day]`. Never invent pay, policies, names or dates.

- The new hire's first name or the name they go by, the start date, and first-day details (time, place or link) or a pasted `day-one-plan`.
- Names of the sender and colleagues, a buddy if there is one, and a contact for questions and for adjustments.
- Mission and values the company has actually written down, core hours, time zones, communication norms, regular meetings.
- Tools in use, internal terms and acronyms.
- Answers for the FAQs: pay day, time off, sick leave, expenses, equipment, working hours.
- Country of employment, if the user wants the pack to cover what to bring or sign on day one.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From a pasted `role-brief`, reuse the title, team, purpose and first outcomes as given. From a pasted `day-one-plan`, copy times, places and links exactly.
2. **Write the welcome email.** Signed by the manager unless the user picks a founder. 150–250 words, warm, personal and plain:
   - a genuine welcome and what they will work on first and why it matters, using only facts from the inputs;
   - who they will meet first, by role (names only if given);
   - when and where to show up only as given, otherwise one line saying day-one details will follow, with `[day-one details]`;
   - an invitation to ask questions before they start, with a contact;
   - how to request anything they need to start well (equipment, schedule, accessibility, how they would like to be introduced), treated confidentially.
3. **Build the welcome guide.** Keep company-wide content in a reusable core and put this hire's team in its own section, so the core can be reused for the next hire.
   - **Company in brief:** what we do, for whom, mission, stage and size, only as given.
   - **How we work:** values only if the company has stated ones (otherwise leave the line out and say so); work model, core hours, time zones; which channel to use for what and expected response times; regular meetings.
   - **Team and who's who:** a table by role with what to ask each person about and how to reach them at work; names only if given.
   - **Tools and access:** what each tool is for and who sets up access. Never include passwords, credentials or access links that grant entry.
   - **Glossary:** internal terms and acronyms from the inputs, explained in plain words.
   - **FAQs:** answer only from what the user gives. Otherwise write `[answer]` plus "Check with [contact]". Never invent policies, amounts, entitlements or dates.
   - **Who to ask for what:** topic → contact role.
4. **Keep logistics out.** Equipment delivery, building access and the first-day schedule belong to the day-one plan: mention them in one line and point to it, or ask the user to paste their first-day details. Do not build a schedule here.
5. **Check.** Inclusive and accessible wording, no invented facts, no personal data beyond what is needed (see Good practice). List every placeholder and open question.
6. **Offer next steps:** plan the first week (`first-week`, which can reuse the who's-who and tools tables), draft a 30-60-90 day plan (`90-day-plan`) or brief a buddy (`buddy-guide`). Also offer a shorter email, a chat-message version or another language.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Welcome email: [first name] · [role]

**Subject:** Welcome to [company], [first name]

Hi [first name],

[Welcome, and why the team is glad they are joining: 1–2 sentences.]

[What they will work on first and why it matters.]

[Who they will meet first, by role.]

[First-day details exactly as given, or: "[contact] will send you the details for your first day (time, place or link, and what to bring) by [date]."]

[Invitation to ask questions before the start, with contact.]

If anything would help you start well (equipment, schedule, accessibility needs or how you'd like to be introduced), tell me or [adjustments contact]. We'll keep it confidential.

[Sign-off]
[Sender name], [sender role], [company]

## Welcome guide: [company]
*Last updated: [date] · Owner: [guide owner]*

### [Company] in brief
**What we do:** [...] · **Mission:** [as written, or leave out] · **Stage and size:** [...]

### How we work
- **Values:** [only stated values, or remove this line]
- **Work model and hours:** [remote / hybrid / on-site, core hours, time zones]
- **Communication:** [channel → what it's for → expected response time]
- **Regular meetings:** [meeting, purpose, frequency]

### Your team and who's who
| Role | Name | Ask them about | How to reach them at work |
|---|---|---|---|
| [Role] | [name, if given] | [topics] | [work channel] |

### Tools and access
| Tool | What it's for | Who sets up your access |
|---|---|---|

### Glossary
| Term | What it means |
|---|---|

### FAQs
- **When is pay day?** [answer as given, or "[pay day]: check with [contact]"]
- **How do I book time off or report sickness?** [...]
- **How do I claim expenses?** [...]
- **What equipment do I get, and who helps if it breaks?** [...]

### Who to ask for what
| Topic | Ask |
|---|---|
| Your role, priorities and first weeks | [manager role] |
| Pay, contract and time off | [HR or founder contact] |
| Laptop, accounts and access | [IT or ops contact] |
| "How do we do X here?" | [buddy, if any, or team contact] |
| Adjustments or anything confidential | [adjustments contact] |

**Open questions:** [list, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Inclusive language:** gender-neutral wording; use the name the new hire gave; never assume pronouns, background, family situation, religion, diet or abilities. Invite them to share pronouns or needs if they wish, never require it. Any social plan (welcome lunch, team drinks) is optional, includes alcohol-free and dietary options asked about privately, and works for remote and part-time people.
- **Accessibility:** clear headings, short paragraphs, plain language, acronyms explained on first use, descriptive link text, no key information only in images or video; offer the guide in another format on request.
- **Privacy:** the pack needs only the new hire's first name, role, team and start date. Leave out home address, date of birth, ID numbers, bank details, salary and health information. List colleagues by role and work channel; add names, photos or personal phone numbers only with their consent. Suggest a placeholder name when sharing drafts for review.
- **Honesty:** no invented values, perks, policies, pay dates or team names. A visible placeholder beats a confident guess.
- **No pre-start work:** the email welcomes, it does not assign tasks. Reading the guide before the start is optional; paperwork goes through the employer's formal start process.
- **Reusable core:** keep company-wide sections generic, date the guide and name an owner who updates it when tools, people or policies change.

## Limits and escalation

- Some countries require employers to give new employees specific information or documents at or before the start (written terms, policies, safety or data-protection notices); this pack does not replace them. When the country is known, add one line: "Check which information and documents [country/region] requires you to give new employees at the start." Do not state legal conclusions.
- Recommend an employment lawyer or qualified HR specialist when FAQ answers would state contractual terms (probation, notice, leave entitlements, pay) that are not already in a written contract or handbook, when the new hire is employed in a different country from the company, when the start depends on a visa or work permit, or when a requested adjustment relates to disability, health or religion and may need a formal process.
