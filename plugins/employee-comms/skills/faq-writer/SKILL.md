---
name: faq-writer
description: Writes FAQs for an internal announcement from a company update, policy notice, change message or policy text, and returns an employee FAQ with clear answers grouped by topic plus a manager Q&A with the hard questions, suggested answers and what not to say. Use when the user asks for FAQs, likely employee questions or manager talking points about an announcement, or says things like "write FAQs for this announcement", "what will employees ask about this change", "prepare managers for questions from their teams" or "turn this policy into a Q&A". Not for the announcement itself (company-update, policy-notice or change-message).
metadata:
  department: employee-comms
---

# FAQ writer

Turn one internal announcement or policy into an employee FAQ that answers what people will really ask, and a private manager Q&A that prepares managers for the hard questions, using only approved facts.

## When to use

- After an announcement is drafted or sent, to answer the questions it will raise.
- Turning a policy, leave guide or long document into a Q&A employees can scan.
- Preparing managers for their team's questions and reactions, especially on sensitive changes.
- Updating an existing FAQ with the questions people actually asked.

Not for: writing the announcement itself (use `company-update` for an all-staff update, `policy-notice` for a new or updated policy, `change-message` for an organisational, process or tool change), drafting the policy (`policy-draft` in the policy-handbook plugin) or sharing survey results (`survey-summary`).

## Inputs

Accept whatever the user has: the output of `company-update`, `policy-notice` or `change-message`, a policy or leave explainer from `policy-draft` or `leave-guide` (policy-handbook plugin), any announcement or policy text pasted by hand, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The source text: the announcement, policy or change. Answers come only from it and from facts the user confirms.
2. Who it affects: everyone or specific groups (teams, locations, roles, contract types), and whether any group is affected differently.
3. Who employees should ask (role or person, and channel), and who owns the answers the source does not give (HR, leadership, a named role).
4. The country or countries of employment, only if the topic touches pay, hours, contracts, leave, personal data or job security.

**Optional.** Use if given; otherwise leave a visible placeholder like `[HR contact]`. Never invent answers, entitlements, amounts, dates, names or support the company has not confirmed.

- Questions already received from employees or managers (anonymise them).
- Extra facts the user can confirm: transition details, support offered, decisions still pending and when they are expected.
- Which deliverables (default: both), the FAQ date and where it will be published.
- Workforce details that change the questions: shifts, frontline, remote, part-time, people on leave, languages read.
- Whether the announcement has already gone out or the FAQ goes out with it.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the source and list the facts it actually states: what, why, who, when, what to do, support and contact. Ask only for missing required items.
2. **Check sensitivity.** If the source involves layoffs or redundancies, restructuring, changes to pay, hours, benefits or contracts, or legal obligations (for example monitoring, personal data or a statutory change), use strict mode: answers state only approved facts, with no reassurance beyond them, and both deliverables carry the legal-review flag.
3. **Anticipate the questions.** Think through each group of readers: affected and unaffected teams, part-time and shift workers, remote and frontline staff, people on leave, new joiners, other locations, and managers. Phrase questions the way employees would ("Do I have to...?", "What happens to my...?"), not in policy language.
4. **Write the employee FAQ.** 8–15 questions grouped by topic (see the template); skip topics that do not apply rather than padding. Answer each in 1–3 plain sentences taken only from the source or from facts the user confirmed. When the source does not answer a question, do not guess: write `[answer needed from: owner]` and add it to "Open questions to resolve before publishing".
5. **Write the manager Q&A.** Cover the four standard hard questions plus 2–5 specific to this announcement (for example "Will my pay change?", "What happens to [colleague]?", "Is there more to come?"). Give each a suggested honest answer grounded in the source and what not to say; use "I don't know yet, I'll find out" wherever the source is silent. Add escalation routes and the reminder to listen and log questions.
6. **Check.** Every answer traces to the source or a confirmed fact; numbers, dates and names match the source exactly; the FAQ never says more than the announcement (if it must, flag the gap so the announcement is corrected too); no individual's situation is discussed.
7. **List open questions and placeholders,** then offer next steps: resolve open questions with their owners before publishing, translate the FAQ or shorten it for team chat, and re-date it each time it is updated.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
# FAQ: [Announcement or policy name]

**Last updated:** [date]. We will update this FAQ as new questions come in.
**Who to ask:** [role or person] via [channel] · **Full details:** [link to the announcement or policy]
**Legal review needed before publishing:** [reason]. Remove once reviewed. (Strict mode only.)

## What's changing
**[Question in employees' own words]**
[Answer in 1–3 plain sentences, from the source only, or [answer needed from: owner]]

## Why
[Questions and answers, same format]

## Who it affects
[Include questions such as "I work part-time / I'm on leave / I started last month: does this apply to me?"]

## When
[Key dates exactly as in the source]

## What I need to do
[Actions and deadlines, or "Nothing, unless..."]

## What it means for me
[Only what applies: pay, hours, role, team, location, leave, tools]

## Where to get help
[Who to ask, how and by when; support the company has confirmed]

---

## Open questions to resolve before publishing
| Question | Owner | Who will ask it |
|---|---|---|
| [Question] | [HR / leadership / role] | [Group] |

---

# Manager Q&A: [Announcement or policy name]

**For managers only. Do not forward or post.** Prepared [date]; updates will come from [HR contact].
**Legal review needed before use:** [reason]. (Strict mode only.)

## Key facts you can share
- [3–5 approved facts from the source, nothing beyond them]

## Hard questions
**"Is my job at risk?"**
- **Suggested answer:** [Honest answer from the source, or "I don't know yet. I'll find out and come back to you by [date]."]
- **Don't say:** [For example "Nobody will lose their job", unless the source confirms it]

**"Why wasn't I told earlier?"** · **"Is this negotiable?"** · **"What if I disagree?"**
[Same format for each, then 2–5 questions specific to this announcement]

## What not to say
- No promises or guarantees beyond the approved facts ("Don't worry, nothing will change for you").
- No speculation about future decisions, other teams or what "really" happened.
- No blaming leadership, HR or other teams, and no distancing ("I don't agree either, but...").
- Nothing confidential, and nothing about another person's pay, performance, health or situation.
- No legal interpretations ("That's not legal", "They can't do that"): pass legal questions to [HR contact].

## When to say "I don't know yet"
When details are not decided, the question is about one person's case, or timing is not confirmed. Say "I don't know yet. I'll find out and come back to you by [date]," then do it.

## How to escalate
- Questions you can't answer: send them to [HR contact or leadership] via [channel] within [timeframe].
- Individual concerns, wellbeing worries, complaints or legal questions: [HR contact], the same day.
- Questions from outside the company (press, clients, candidates): [comms owner].

## Listen and log
- Let people react before you answer; acknowledge how they feel without arguing or defending.
- Offer a 1:1 to anyone who seems worried, and check in again a few days later.
- Log recurring questions without names and send them to [FAQ owner] by [date], so the FAQ can be updated.

**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Plain, inclusive language:** short sentences, "you" and "we", no jargon or acronyms, gender-neutral wording. Make the FAQ easy to read on a phone and to translate; offer versions in the other languages employees read.
- **Reach every group:** do not assume a default employee (full-time, office-based, no caring duties). Cover part-time, shift, remote and frontline staff, people on leave and new joiners, and suggest sharing the FAQ where people without email or a laptop will see it.
- **Bias:** groups are treated differently only where the source says so and gives a reason; flag any difference that looks unexplained.
- **Privacy:** an FAQ is general. No names, individual cases or personal data; anonymise pasted employee questions and ask for no personal data the task does not need (usually none).
- **Honesty:** "This hasn't been decided yet; we'll update this FAQ by [date]" beats a reassuring answer that may prove wrong. Keep both deliverables consistent: same facts, same dates.
- **Tone:** empathetic for unwelcome news, neutral for routine changes, never upbeat about losses.

## Limits and escalation

- Rules on informing and consulting employees or their representatives, notice before changes take effect, and what counts as a change to terms depend on jurisdiction, contracts and collective agreements. When the country is known, add one line: "Check the information and consultation rules for [country/region] before publishing." Do not state legal conclusions or interpret entitlements.
- In strict mode, recommend that an employment lawyer or qualified HR specialist reviews both deliverables before they go out, and that the company checks whether employee representatives, a works council or a union must be informed or consulted first.
- Also recommend an employment lawyer or specialist when questions concern individual entitlements (severance, notice, contract changes), discrimination, whistleblowing, monitoring or personal data, or when managers report a grievance or collective objection.
- Individual cases never go in the FAQ: route them to [HR contact].
