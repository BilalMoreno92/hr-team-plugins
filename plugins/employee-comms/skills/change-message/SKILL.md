---
name: change-message
description: Plans and writes the communication of an organisational, process, tool, leadership or location change from decision notes, and returns a communication sequence (managers first, then the people affected, then everyone), the all-staff message, a manager briefing with talking points and a timeline, with a strong legal-review flag for layoffs, restructuring or pay changes. Use when the user asks to communicate a reorganisation, layoffs or redundancies, outsourcing, new manager, team merger, office move, tool rollout or other change, or says things like "announce the team restructure", "how do we tell people we're moving offices", "write the message about our new reporting lines" or "help me communicate this change to the company". Not for announcing a policy (policy-notice). For layoffs it still plans the communication, and leaves individual notices and selection criteria to an employment lawyer.
metadata:
  department: employee-comms
---

# Change message

Plan and write how an organisational, process, tool, leadership or location change reaches people, so the people affected hear it first, managers are ready and everyone gets the same honest story.

## When to use

- A reorganisation, a team merger or split, new reporting lines, or a new manager or leader.
- A process change or tool rollout, an office move, or a change to where or how a team works.
- Hard news such as layoffs, restructuring or pay and benefit changes: the plan and the all-staff message still come out, behind a legal-review flag.

Not for: announcing a new or updated policy (use `policy-notice`), the full employee FAQ and manager Q&A (`faq-writer`), regular all-staff news (`company-update`) or designing the new structure (`org-mapper` in the workforce-planning plugin). Individual notices to affected employees, dismissal or redundancy letters, selection criteria and settlement terms are out of scope: they need an employment lawyer.

## Inputs

Accept whatever the user has: decision notes, an org chart before and after, the output of `org-mapper`, leadership meeting notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. What is changing, and its status: decided, or a proposal still open to consultation.
2. Why: the reasons leadership is ready to share.
3. Who is affected and how (teams, roles, locations, rough numbers; no names needed), and whether any role is removed or changed, or any pay, benefits, hours, contract terms or work location change.
4. Timing: the effective date and the planned announcement date. If point 3 includes any of those changes, also the country or countries where the affected people work.

**Optional.** Use if given; otherwise leave a visible placeholder like `[Q&A date]`. Never invent reasons, dates, numbers of affected people, names or support offers.

- Who sends the all-staff message and who briefs managers (default: the most senior accountable leader sends it; each manager tells their own team).
- What stays the same, what is not decided yet, and when it will be.
- Channels available (email, chat, intranet, all-hands, team meetings, notice boards), and who has no company email, works shifts, works remotely across time zones, is on leave or needs another language.
- Support the company will really offer: Q&A sessions, training for a new tool, travel help for a move, an employee assistance programme.
- Employee representatives (works council, union, staff forum) and whether they have been informed or consulted.
- Tone, length and language (default: plain, direct and warm, in the language the user writes in).

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items.
2. **Apply the legal brake.** A change is sensitive if it involves layoffs or redundancies, restructuring that removes or materially changes roles, cuts to pay, benefits or hours, or a relocation or transfer that changes contract terms. For a sensitive change:
   - Still produce the sequence and the all-staff message, but put the legal-review flag from the output format at the top and mark the message "Draft: do not send before legal review".
   - If consultation may be required, write the message as a proposal, not a final decision, and leave out anything a lawyer has not cleared.
   - Never draft individual notices, selection criteria or scoring sheets, dismissal or redundancy letters, settlement terms or severance figures, even when the user asks for them directly. Say in one line that these must be prepared with an employment lawyer, then deliver the rest.
   - Never state local law from memory: no article numbers, thresholds, consultation or notice periods, compensation formulas or named legal procedures. Turn each such point into a question for the lawyer, written as `[check with employment lawyer: …]`.
3. **Build the sequence.** Default order, with gaps of hours rather than days to avoid leaks:
   - **Prepare:** the decision is final (or its consultation status is clear), legal review is done where needed, every message is ready, and the FAQ and manager Q&A are drafted (`faq-writer`).
   - **Leadership and managers:** briefed with the manager briefing as close to the announcement as possible, ideally the same morning or the day before, and asked to keep it confidential until the all-staff message.
   - **Directly affected people:** told first and privately by their manager (with HR or a senior leader for hard news), in person or on video, never by email or chat alone, with time for questions.
   - **Everyone:** the all-staff message the same day, plus an all-hands or team meetings if used.
   - **Follow-ups:** a Q&A session within a few days, manager check-ins with affected people, the published FAQ, a reminder before the effective date and a check-in a few weeks after it.
4. **Set the timing.** Use the real announcement date with weekdays, or relative days (D−1, D0, D+3). For hard news, avoid Fridays, the day before a holiday and late afternoons; prefer early in the week and the morning in the affected people's time zones. Prepare a short holding line in case the news leaks before D0.
5. **Reach everyone at the same step.** People on leave get a personal call or message from their manager, through a channel they agreed to, before or with the all-staff message. Frontline and shift workers get a briefing at shift start, printed notices or messaging. Remote staff get video, not email alone. Add translated versions when needed.
6. **Write the all-staff message.** What is changing, in the first two sentences; why, using only the reasons given; what stays the same; who is affected, at team, role or location level; when; what happens next; support; where to ask. Say plainly what is not known yet and when people will hear more. No spin, and no euphemisms that hide the impact ("rightsizing", "exciting journey").
7. **Write the manager briefing.** Context and why, three key messages, talking points, likely reactions (worry about jobs, "why now?", "what does this mean for me?", anger or silence) with how to respond, what managers must not say or promise, their actions with deadlines, and escalation contacts. Point to `faq-writer` for the full manager Q&A.
8. **Check and offer next steps.** The same facts appear in every deliverable and every placeholder is listed. Offer `faq-writer` for the employee FAQ and manager Q&A, a short team-chat version, an all-hands script or translations.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

Include the legal-review flag only for a sensitive change (step 2).

```markdown
> **LEGAL REVIEW REQUIRED BEFORE ANYTHING IS SENT**
> This change involves [layoffs / role changes / pay or benefit cuts / contract changes]. In many countries, employees or their representatives (works council, union) must be informed or consulted, and notice periods respected, before a change like this is announced or decided. Have an employment lawyer review this plan and every message for [country/region] first. Individual notices, selection criteria, dismissal letters and settlement terms are not drafted here.

## Change communication plan: [change in a few words]

**Change:** [one line] · **Status:** [decided / proposal subject to consultation] · **Effective:** [date]
**Affected:** [teams, roles, locations, approximate number] · **Sender:** [name, role]

### 1. Sequence and timeline
| When | Step | Audience | From | Channel | Materials |
|---|---|---|---|---|---|
| [D−1, time] | Brief leadership and managers | [who] | [leader] | Meeting or video | Manager briefing |
| [D0, time] | Tell directly affected people | [teams or roles] | Their manager [+ HR] | In person or video | Talking points |
| [D0, time] | All-staff announcement | Everyone | [sender] | [email / all-hands] | All-staff message |
| [D+1 to D+3] | Q&A session and team conversations | Everyone | [leader], managers | [channel] | FAQ (`faq-writer`) |
| [before effective date] | Reminder of what happens next | [who] | [owner] | [channel] | [short message] |
| [effective date + 2–4 weeks] | Check-in on how the change is going | [who] | Managers | 1:1s or team meeting | [questions] |

**Reaching everyone:** [on leave] · [frontline and shift] · [remote and time zones] · [languages]
**If it leaks before D0:** "[holding line]"

### 2. All-staff message
**Subject:** [plain subject that names the change]

[What is changing, in 1–2 sentences.]
[Why: the reasons given.]
[What stays the same.]
[Who is affected and how, at team, role or location level.]
[When, and what happens next.]
[What we don't know yet, and when you will hear more.]
[Support, and where to ask: Q&A date, contact, FAQ link.]

[Sign-off: sender name and role]

### 3. Manager briefing
**Context and why:** [short summary] · Confidential until [D0, time].
**Key messages:** 1. [...] 2. [...] 3. [...]
**Talking points:** [5–7 bullets]

| Likely reaction | How to respond |
|---|---|
| [e.g. "Is my job safe?"] | [honest answer within what is known, or "I don't know yet; I'll find out by [date]"] |

**Do not say or promise:** [e.g. "there will be no more changes", speculation, details about named colleagues, anything beyond the key messages]
**Your actions:** [tell your team by [time]; 1:1s with affected people by [date]; pass questions to [HR contact]]
**Escalate to:** [HR contact] · [leader] · [legal contact, for any question about contracts, pay or jobs]

**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Affected people first, with dignity:** nobody should learn about a change to their own job, manager or workplace from an all-staff message, a leak or a colleague.
- **Honesty:** say plainly when jobs, pay or locations are affected; acknowledge uncertainty; promise only what leadership has committed to.
- **Inclusive language and accessibility:** plain words, short sentences and headings; captions or written notes for recorded all-hands; versions for people without email or who read another language.
- **Bias check:** if the change falls harder on some groups (part-time staff, people with caring duties, disabled or older employees, one site), flag it for HR and legal review; do not decide who is affected.
- **Privacy:** work at team, role or location level. Name individuals in the all-staff message only with their agreement (for example a new leader, or a departing manager with agreed wording). Never mention health, performance or personal reasons for anyone's change.
- **Consistency:** every audience gets the same facts, and managers hear them before their teams.

## Limits and escalation

- Rules on informing and consulting employees or their representatives, notice periods and changes to contract terms depend on the country and the contract. Add one line: "Check consultation, notice and contract rules for [country/region] with an employment lawyer before announcing." Do not state legal conclusions.
- Recommend an employment lawyer before anything is sent for any sensitive change (step 2), a transfer of staff to another employer, an acquisition or merger, a change affecting people on parental, sick or other protected leave, a change that employee representatives must be involved in, or a change across several countries.
- Recommend HR or a qualified specialist when an employee raises a grievance, alleges discrimination or threatens a complaint about the change; offer only a brief, neutral acknowledgement.
- Signpost only support the company really offers; if someone seems to be in distress, point them to that support or to professional help.
