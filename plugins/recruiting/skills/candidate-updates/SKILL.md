---
name: candidate-updates
description: Drafts status messages to individual candidates already in a hiring process, from pipeline notes or an interview debrief, and returns ready-to-send emails for application received, next steps, scheduling, delays and rejections at any stage, with optional criteria-based feedback. Use when the user asks to update, reply to, keep warm or reject a candidate, or says things like "tell the candidate they're moving to the next round", "write a rejection email after the final interview", "let candidates know we're running late" or "how do I say no kindly to this applicant". Not for first contact with passive candidates (outreach-writer), aggregate pipeline metrics (hiring-report) or making the offer (offer-packet).
metadata:
  department: recruiting
---

# Candidate updates

Write clear, kind and timely messages to candidates who are already in a hiring process, so nobody is left waiting or guessing.

## When to use

- Confirming an application, moving someone to the next stage, scheduling or rescheduling an interview, or warning about a delay.
- Saying no, before or after interviews, or keeping a strong candidate warm for future roles.
- The same message for several candidates at once (batch mode with merge fields).

Not for: first contact with people who have not applied (use `outreach-writer`), pipeline numbers or conversion rates (`hiring-report`), or offer letters and offer calls (`offer-packet`).

## Inputs

Accept whatever the user has: pipeline status or ATS notes, the output of `debrief-summary` or the role's scorecard from `role-brief`, pasted emails from the candidate, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Message type: application received, next stage, scheduling or rescheduling, delay, keep warm, rejection before interview, or rejection after interview.
2. Role title and the candidate's current stage.
3. The facts the message must carry: next step and format, proposed dates or slots, new timeline, or the decision.
4. One candidate or a batch (if a batch, which details change per person).

**Optional.** Use if given; otherwise leave a visible placeholder like `[interviewer name]`. Never invent names, dates, deadlines or reasons.

- Candidate first name (or use `[first name]`), sender name and role, company name.
- What to expect at the next stage: format, length, who they will meet, how to prepare.
- How to request reasonable adjustments, and a contact for questions.
- For keep-warm: which future roles, how long data would be kept, and the company's retention policy.
- For rejections after interview: whether the user explicitly wants feedback included, and the role's stated criteria or debrief.
- Channel (default: email), tone (default: warm, direct, plain) and language (default: the language the user writes in).

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Identify the message type, stage and facts. Ask only for missing required items.
2. **Draft the message** with the matching pattern below. Subject line, one idea per paragraph, the key news in the first two sentences, a clear next action and a date or timeframe when one exists.
   - **Application received:** thank them, confirm the role, say what happens next and when they will hear back.
   - **Next stage:** good news first, then format, length, who they will meet, how to prepare, how to request reasonable adjustments.
   - **Scheduling or rescheduling:** offer 2–3 slots with time zone, or a booking link placeholder; for rescheduling, apologise briefly if the company caused it, no long excuses.
   - **Delay:** acknowledge the wait, give a new realistic date (or `[new date]`), confirm they are still being considered.
   - **Keep warm:** be honest that there is no role now; ask for explicit consent to keep their details, say for how long and how to withdraw.
   - **Rejection before interview:** short, respectful, no reasons, thank them for their time.
   - **Rejection after interview:** thank them for the effort they put in, give the decision early and clearly, no false hope.
3. **Feedback only on request.** Rejections are generic by default and give no reasons. If the user explicitly asks for feedback, add at most 2 points tied strictly to the role's stated criteria (scorecard or debrief), framed as observable evidence, not personality. Then run the bias check and add the legal warning (see Good practice and Limits).
4. **Batch mode.** If several candidates share the message, return one template with merge fields (`{first_name}`, `{role}`, `{slot}`…) and a table of the values per candidate. Never put personalised feedback in a batch template.
5. **Check.** Placeholders listed, tone consistent, nothing promised that the user did not confirm.
6. **Offer adjustments:** shorter version, another language, a phone or chat script, or a follow-up message.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Message: [message type] · [role] · [stage]

**Subject:** [subject line]

Hi [first name],

[Key news in 1–2 sentences.]

[Details: next step, format, slots, new timeline or decision.]

[What to expect / how to prepare / how to request reasonable adjustments, when relevant.]

[Clear next action and timeframe.]

[Sign-off]
[Sender name], [sender role], [company]

## Feedback check (only if feedback was requested)
| Feedback point | Criterion from the role | Bias check |
|---|---|---|
| ... | ... | OK / rewritten because ... |

> Written feedback can carry legal risk; have it reviewed before sending.

## Batch values (only in batch mode)
| first_name | role | [other merge fields] |
|---|---|---|

**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **Respond and close the loop:** every candidate who applied or interviewed should hear a final outcome. Suggest a response time the company can keep.
- **Bias check on any feedback:** remove anything about age, gender, accent, appearance, family or caring duties, health or disability, pregnancy, religion, nationality or origin, or "culture fit". Replace vague judgements ("not senior enough", "not a fit") with the specific criterion, or drop the point.
- **Inclusive language:** gender-neutral wording, plain language, no jargon or internal stage names the candidate would not know.
- **Reasonable adjustments:** invite candidates to ask for them before every interview stage, with a named contact.
- **Privacy:** use only the details the message needs (first name, role, stage). Do not paste full interview notes or scores into a message; suggest anonymising candidates when sharing drafts for review. Keep-warm messages need a clear consent request and retention period.
- **Honesty:** do not say "we'll keep your CV on file" unless the company will and has consent; do not give fake reasons for a rejection.

## Limits and escalation

- Rules on candidate data, retention and consent, and on giving rejection reasons, differ by country. When the location is known, add one line: "Check local data-protection and hiring rules for [country/region] before sending." Do not state legal conclusions.
- Stop drafting a routine reply and recommend an employment lawyer or qualified HR specialist when a candidate alleges discrimination, asks for access to or deletion of their personal data, disputes or appeals a decision, or threatens a complaint. Offer only a brief, neutral holding reply that acknowledges receipt and gives a timeframe.
- Offer-stage messages (verbal offer, offer letter, negotiation) belong to `offer-packet`.
