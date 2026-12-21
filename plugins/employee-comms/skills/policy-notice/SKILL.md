---
name: policy-notice
description: Announces a new or updated workplace policy to employees from a policy draft, leave guide or summary of the change, and returns a notice that explains what is changing, who it affects, when it takes effect, what employees need to do and where to find the full policy, plus a short reminder and an optional acknowledgement request. Use when the user asks to announce, communicate or roll out a policy, or says things like "announce our new remote work policy", "tell staff about the updated expenses rules", "write an email introducing the new leave policy" or "ask everyone to acknowledge the code of conduct". Not for writing the policy itself (policy-draft) or announcing a reorganisation or process change (change-message).
metadata:
  department: employee-comms
---

# Policy notice

Announce a new or updated workplace policy so every employee knows what is changing, whether it applies to them, when it starts and what they need to do, with a notice that summarises the policy and never replaces or rewrites it.

## When to use

- Announcing a new policy once its text is approved, for example remote work, expenses, leave or a code of conduct.
- Communicating an update to an existing policy, showing what changes before and after.
- Asking employees to read and acknowledge a policy, and reminding them before it takes effect.

Not for: writing or changing the policy itself (use `policy-draft` in the policy-handbook plugin), announcing a reorganisation, process, tool, leadership or location change (`change-message`), or the employee FAQ and manager Q&A that follow the notice (`faq-writer`).

## Inputs

Accept whatever the user has: the output of `policy-draft` or `leave-guide` from the policy-handbook plugin, the approved policy text, the old and new versions side by side, a summary of the change, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The policy itself: its approved text or a summary of what it says. For an update, the current rule and the new one.
2. Who it applies to, and anyone it does not (locations, teams, contract types, roles).
3. When it takes effect (or "not set yet"), what employees need to do and by when, and whether they should acknowledge it.
4. The country or countries where the affected employees work.

**Optional.** Use if given; otherwise leave a visible placeholder like `[link to full policy]`. Never invent dates, amounts, entitlements, rules or reasons.

- Why the policy exists or changed, in the user's own words.
- Transition period, exceptions, or what happens to existing arrangements.
- Where the full policy lives, the policy owner, the contact or channel for questions, and any Q&A session.
- Sender (default: the policy owner, HR or a founder), channel, tone (default: clear, neutral, plain) and languages.
- Acknowledgement method (form, HR system, e-signature, reply, paper) and deadline.
- Groups without regular company email access (frontline, shift, field, on leave) and whether managers will be briefed first.
- Whether a works council, union or other employee representatives are involved.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. From a pasted `policy-draft` or `leave-guide`, take scope, dates, rules, amounts and contacts exactly as written.
2. **Screen for red flags before drafting.** Check whether the change reduces pay, benefits, leave or other entitlements; changes contract terms (hours, place of work, duties, notice); introduces or extends monitoring of employees; concerns discipline, grievances or data protection; or affects people covered by a works council, union or collective agreement. If so, open the output with a review box: say it may need consultation with employees or their representatives, or individual agreement, depending on the country, and recommend legal review before announcing. Still draft the notice if asked, marked "Draft: do not send until reviewed".
3. **Extract the key facts** and keep each one traceable to the policy: what changes, who, when, what to do, where to read it. Add no rules, entitlements, amounts, examples or exceptions the policy does not contain. Where the policy is silent or unclear on something employees will ask, list it under open questions, not in the notice.
4. **Write the notice** with the template below, in 200–400 words:
   - a specific subject and a one-sentence summary (what, for whom, from when);
   - why, only with the reasons given; otherwise drop the section rather than guess;
   - what's changing: key points for a new policy, a before/after table for an update;
   - who it applies to and who it does not;
   - the effective date only as given (otherwise `[effective date]`) and any transition period;
   - what employees need to do and by when, or that nothing is needed;
   - where to read the full policy and who to ask;
   - a closing line saying the full policy prevails if the summary differs.

   Keep numbers, limits, eligibility and deadlines in the policy's own words. If a point needs interpretation, point to the section of the policy instead of paraphrasing it.
5. **Write the short reminder** for chat or a team channel (500 characters or fewer), to send closer to the effective date: the change, the date, the action and the link.
6. **Write the acknowledgement request** if the user wants one, or offer it. Explain what acknowledging means: received, read and understood. Where agreement matters (a change to contract terms, consent to data processing), say clearly that acknowledging is not agreeing, and never use it as consent. Give the method, the deadline, a contact, and how people on leave or without email access will be asked. Mention consequences of not acknowledging only if the policy states them.
7. **Add rollout tips** that fit this policy and audience: brief managers first with the notice and an FAQ; pick the timing (not Friday evening, the eve of a holiday or right after unrelated bad news, and with time for questions before the effective date); reach people without company email through managers, team huddles, printed notices or on their return from leave; offer accessible formats and the languages the workforce uses.
8. **Check and offer next steps.** Compare every statement in the notice with the policy, then list placeholders and open questions. Offer an employee FAQ and manager Q&A (`faq-writer`), a version for another channel or another language.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
> **Review before sending:** [Only if a red flag applies: what it is, that it may need consultation or individual agreement depending on the country, and that legal review is recommended. Otherwise remove this box.]

## Policy notice: [policy name]

**Subject:** [New / Updated] [policy name]: what's changing from [effective date]
**From:** [sender, role] · **To:** [audience] · **Channel:** [email / intranet]

[One sentence: what is changing, for whom, from when.]

**Why**
[Only reasons given by the user or the policy. Remove if none.]

**What's changing**
- [New policy: 3–6 key points, in the policy's own terms]

| Topic | Until [date] | From [effective date] |
|---|---|---|
| [topic] | [current rule] | [new rule] |

**Who it applies to**
[Groups covered.] It does not apply to [excluded groups, or remove this sentence].

**When**
From [effective date]. [Transition period or arrangements, only as given.]

**What you need to do**
- [Action] by [date] [or: "Nothing for now. Please read the full policy before [effective date]."]

**Full policy and questions**
Read the full policy here: [link to full policy]. Questions? Contact [contact or channel]. [Q&A session, if any.]

This notice is a summary. If anything in it differs from the full policy, the full policy applies.

[Sender name], [sender role]

## Short reminder (send around [date])
[500 characters or fewer: policy name, key change, effective date, action and deadline, link.]

## Acknowledgement request
**Subject:** Please confirm you've read the [policy name] by [deadline]

Acknowledging means you have received, read and understood the policy. [Where agreement matters: "It does not mean you agree with it."] [How to acknowledge: method and link.] [Deadline.] [If you're on leave or don't use company email: how and when you'll be asked.] [Questions: contact.]

## Rollout tips
- [3–6 tips specific to this policy and audience]

**Open questions:** [what the policy does not answer that employees will ask, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
```

Use the bullets for a new policy and the table for an update, and remove the other. Leave out the acknowledgement request if the user does not want one.

## Good practice

- **Summarise, never rewrite:** the notice points to the policy; it is not a second version of it. Never state rights, entitlements or terms beyond what the user's policy text says, and never soften or harden a rule to make the message read better.
- **Honest tone:** neutral and respectful. If the change is unwelcome (less flexibility, tighter limits), say so plainly with the reasons given; no spin such as "exciting news" and no blame on individuals or groups.
- **Inclusive language and bias:** gender-neutral wording; use the policy's own eligibility terms, otherwise neutral ones ("parents", "partners", "caregivers"); never assume family situation, religion, health or abilities. If the policy treats groups differently (part-time, remote, frontline, by location or seniority), say so clearly and flag any difference that could disadvantage a protected group for review.
- **Accessibility:** plain language, short sentences, headings; the essentials in the message body, not only in an attachment, image or PDF; descriptive link text; offer other formats and languages on request.
- **Privacy:** the notice needs no personal data. Do not mention individuals or cases that prompted the policy. Chase missing acknowledgements individually, never in group messages, and keep acknowledgement records only as long as needed, with limited access.

## Limits and escalation

- Whether a policy can be introduced or changed by notice, how much notice is required, who must be informed or consulted first, how acknowledgement works and which languages policies must be provided in all vary by country and contract. Add one line: "Check the rules on introducing or changing workplace policies in [country/region] before announcing." Do not state legal conclusions.
- Recommend an employment lawyer or qualified HR specialist before announcing when the change reduces pay, benefits, leave or other entitlements; changes contract terms (individual agreement may be needed); introduces or extends monitoring or surveillance of employees (devices, email, location, cameras); concerns discipline, grievances or data protection; involves a works council, union or collective agreement (consultation may have to come first); treats groups differently in a way that could be discriminatory; or covers employees in several countries.
- When employees are likely to ask what the policy means for their own rights or contract, route those questions to [contact] instead of answering them in the notice.
