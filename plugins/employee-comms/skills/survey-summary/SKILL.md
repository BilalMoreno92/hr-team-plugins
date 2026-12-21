---
name: survey-summary
description: Turns employee survey results or a pulse analysis into a summary for employees, and returns the response rate, key themes in plain words, what is going well, what needs work and a you-said, we-will-do list of actions with owners and dates, protecting anonymity with a minimum group size and no identifiable quotes. Use when the user asks to share, communicate or present survey results to staff, or says things like "share the engagement survey results with the team", "write a you said we did update", "summarise the pulse survey for everyone" or "how do we report back on the survey". Not for analysing the survey data for HR and leaders (pulse-analysis) or the recurring company update (company-update).
metadata:
  department: employee-comms
---

# Survey summary

Report employee survey results back to everyone in plain, honest words, with the actions leadership has actually agreed and without exposing who said what.

## When to use

- Sharing the results of an engagement, pulse, wellbeing or other all-staff survey with employees.
- Writing a "you said, we will do" update, or a later "you said, we did" progress update.
- Giving managers talking points to discuss the results with their teams.

Not for: analysing the data for HR and leaders, such as drivers, segment comparisons or priorities (use `pulse-analysis` in the people-reporting plugin), the recurring all-staff update (`company-update`), or an FAQ about the results (`faq-writer`, which can take this summary as input). Designing the survey is out of scope.

## Inputs

Accept whatever the user has: the output of `pulse-analysis` (people-reporting plugin), results tables, the survey tool's export summary, a leadership action plan, or files if the environment can read them. Extract everything you can before asking anything. Aggregated results and theme summaries are enough: don't ask for raw comment exports or respondent-level data.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The survey: name or type, when it ran, and participation (how many took part out of how many invited, as given).
2. The results: scores or percentages per question or area, and the main comment themes if there were open questions.
3. The actions leadership has agreed, each with an owner (role) and timing, or "none agreed yet".
4. Any results broken down by group (team, location, tenure, demographics) and the number of respondents in each; the minimum group size for reporting (default 5).

**Optional.** Use if given; otherwise leave a visible placeholder like `[next survey date]`. Never invent scores, rates, trends, themes, actions, owners, reasons or dates.

- Results of the previous survey, for comparison (only if the questions and scale match).
- Progress on actions promised after the previous survey.
- What leadership has decided not to do yet, and why.
- Sender (default: the CEO or founder), channel (email, intranet, all-hands slides), tone and language (default: the language the user writes in).
- Next survey date, and how people can give further input anonymously.
- Whether managers need talking points; country, and whether there is a works council or employee representatives.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Map the inputs to the output sections and ask only for missing required items. With a `pulse-analysis` output, translate its findings into plain words for employees; don't redo or extend the analysis.
2. **Apply the minimum group size** (default 5, or the user's number). Never report results for a team, location or demographic group with fewer respondents: combine it with a similar group if the combined group reaches the threshold, otherwise leave it out. Also leave out any figure that would let readers work out a small group's results by subtraction (for example, the total and every team but one). Say in the summary that small groups were combined or left out.
3. **Paraphrase, never quote.** No verbatim comments, not even short or "anonymised" ones. Turn comments into themes in neutral, plain words, and remove anything that could identify someone: names, role, team, tenure, location, rare characteristics, specific incidents or distinctive phrasing. Never try to infer who said what; if asked, decline and explain that it breaks the anonymity promise. A point from a single comment, a personal statement such as an intention to leave, or a complaint about one identifiable manager is not a theme: keep it out of the summary and mention it only in the notes for the user.
4. **Screen out disclosures.** If a comment discloses harassment, discrimination, a safety risk, a threat or a risk to someone's wellbeing, keep it out of the summary entirely and flag it only in the notes for the user, without detail (see Limits). A broad pattern, such as several people not feeling safe to speak up, can be a theme in neutral words; a specific incident never is.
5. **Choose 3–5 key themes.** For each: one plain-words sentence and the supporting numbers exactly as given (for example "62% agree that…", with the number of responses if known). No benchmarks, significance claims or trends that are not in the data. Compare with the previous survey only if its results were given; otherwise say nothing about change.
6. **Balance honestly.** List what's going well, then what needs work, with the lowest scores and hardest themes stated as plainly as the best ones. Don't bury, soften or explain away weak results, and don't cherry-pick.
7. **Build the "you said, we will do" table.** One row per theme with an action: action, owner by role, by when, and how progress will be reported. Include only actions leadership has actually agreed; otherwise write `[action to confirm: owner]` and say when a decision will be shared. No vague promises ("we'll look into it"). For a progress update, retitle it "You said, we did" and add a status column (done, in progress, changed, with the reason).
8. **Explain what is not happening yet**, only with the reasons the user gave. Never invent a reason; leave the section out if none is given.
9. **Close the loop:** next steps, the next survey date, how to give further input anonymously, and how employee representatives are involved, if any.
10. **Manager talking points (on request):** key messages, the team's own results only if the team meets the threshold, open questions for the team, how to handle hard questions, and what not to do.
11. **Offer adjustments:** tone, length, another channel or language, a short version for team chat, or an FAQ with `faq-writer`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Survey results: [survey name] · [month and year]

**From:** [sender] · **To:** all staff · **Channel:** [email / intranet / all-hands]

### Thank you
[1–2 sentences of thanks.] [n] of [N] people took part ([response rate]%). [One sentence on why their input matters and what happens next.]

### What you told us
1. **[Theme in plain words]:** [paraphrase] ([supporting number as given]) [change since the previous survey, only if given]
2. ...

### What's going well
- [Area]: [result as given]. [One plain-words sentence.]

### What needs work
- [Area]: [result as given]. [One plain-words sentence, stated plainly.]

### You said, we will do
| You said (theme) | We will do (action) | Owner (role) | By when | How we'll report progress |
|---|---|---|---|---|
| [Theme] | [Agreed action, or [action to confirm: owner]] | [Role] | [Date] | [Channel and frequency] |

### What we're not doing yet, and why
- [Topic]: [reason given by leadership]

### Next steps
- [Next milestone and date] · **Next survey:** [next survey date]

### Keep telling us
[How to give further input anonymously: [channel]. [Employee representatives' role, if any.]]

**How we protected your anonymity:** results are shown only for groups of [5] or more people; smaller groups were combined or left out. No comments are quoted: we summarised them as themes and removed anything that could identify someone.

---

## Manager talking points (if requested)
- **Key messages:** [2–3 points from the summary]
- **Your team's results:** [only if the team has [5] or more respondents; otherwise "use the company-wide results"]
- **Questions to open the conversation:** [2–3 open questions, for example "What would make the biggest difference here?"]
- **Hard questions:** [how to answer, and who to refer people to]
- **Don't:** try to work out who said what, argue with or explain away the scores, or promise actions that are not agreed.

---

**Notes for you (not for sending)**
- **Anonymity checks:** [groups combined or left out, details removed, or "none needed"]
- **Needs a different channel:** [comments to handle through the proper channel, without detail, or "none"]
- **Placeholders to fill:** [list every placeholder left, or "none"]
```

Leave out any empty section (for example "What we're not doing yet") rather than filling it.

## Good practice

- **Honesty builds trust:** the same plain tone for good and bad results; fewer real commitments beat many vague ones, and reporting progress later is what keeps people answering.
- **Plain language and accessibility:** short sentences; explain survey jargon ("eNPS", "favourability") in a few words or avoid it; keep number formats consistent; use real headings and tables, and never convey meaning by colour alone in charts or slides.
- **Inclusive language:** neutral wording; describe groups respectfully and never blame a team or person for results.
- **Bias:** don't let the loudest comments or one team stand for everyone; weigh themes by how often they came up, as given; don't read meaning into small differences.
- **Privacy:** work from aggregated results; suggest removing names and identifying details before pasting; share team-level results only with that team and only above the threshold.

## Limits and escalation

- Rules on survey data (data protection, retention, what employees must be told) and, in some countries, works council or employee representative rights on surveys and the resulting actions depend on jurisdiction. When the country is known, add one line: "Check local data protection and employee consultation rules for [country/region] before sharing survey results." Do not state legal conclusions.
- If there is a works council or employee representatives, suggest checking whether they must be informed or consulted before the results or actions are published, and involving them in the action plan.
- Comments disclosing harassment, discrimination, safety risks, threats or a risk to someone's wellbeing never go in the summary. Tell the user to handle them through the proper channel (HR, the designated contact or speak-up process, urgent help if someone may be at risk), bearing in mind what the survey promised about anonymity, and to take advice from an employment lawyer or qualified specialist on how to act on anonymous disclosures.
- Recommend an employment lawyer or qualified HR specialist when someone asks to identify respondents or see raw data, when results will be shared outside the company, or when the planned actions include restructuring, pay changes or job losses (announce those with `change-message`).
