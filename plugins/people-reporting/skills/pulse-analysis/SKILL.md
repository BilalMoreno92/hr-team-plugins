---
name: pulse-analysis
description: Analyses employee pulse or engagement survey results for HR and leaders, from survey tool exports or results tables, and returns participation, scores by question and theme, changes against the previous survey, differences between groups above a minimum size, comment themes, likely drivers to explore and priority areas to act on, without identifying anyone. Use when the user asks to analyse, interpret or dig into survey data, or says things like "analyse our engagement survey results", "what are the main drivers in this pulse survey", "compare this survey with last quarter" or "which areas should leadership focus on". Not for communicating the results to employees (survey-summary) or the recurring HR dashboard (hr-dashboard).
metadata:
  department: people-reporting
---

# Pulse analysis

Turn pulse or engagement survey results into an honest analysis for HR and leaders: who took part, what the scores and comments say, what changed, which drivers to explore and where to act first, without identifying anyone.

## When to use

- Analysing an engagement, pulse, wellbeing or other all-staff survey for HR, founders or the leadership team.
- Comparing results with the previous survey, or between teams, locations or tenure groups.
- Turning scores and comment themes into hypotheses to explore and up to three priorities.
- Preparing the facts for a leadership action-planning session before results go back to employees.

Not for: communicating the results to employees, such as a "you said, we will do" update (use `survey-summary` in the employee-comms plugin, which takes this analysis as input), the recurring metrics dashboard (`hr-dashboard`) or leaver patterns (`attrition-review`). Designing the survey is out of scope.

## Inputs

Accept whatever the user has: an aggregated export or report from the survey tool, results tables, comment theme counts, the previous survey's results, or a file if the environment can read one. Extract everything you can before asking anything. Aggregated results are enough: never ask for respondent-level data or raw comment exports. If the user pastes them anyway, work only at aggregate level and suggest removing names and identifying details.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. The survey: name or type, when it ran, and how many people were invited and how many responded.
2. Results per question: a short label, its theme if the tool groups questions, the metric and scale (for example % favourable on a 5-point agree scale, mean out of 5, eNPS) and the number of responses.
3. Group breakdowns, if any (team, location, tenure, level), with invited and responses per group, and the minimum group size for reporting (default 5).
4. Comment themes from open questions, with how many comments raised each, or the comments themselves to theme.

**Optional.** Use if given; otherwise leave a visible placeholder like `[previous result]`. Never invent scores, rates, counts, trends, benchmarks, themes or drivers.

- The previous survey's results, with the same questions and scale.
- Significance, confidence or driver analysis, if the survey tool provides it.
- Diversity or other sensitive breakdowns, only already aggregated by the tool (see Good practice).
- Context: recent events (reorganisation, growth, new leaders), what was promised after the last survey, the audience, the country, and whether there is a works council or employee representatives.

If the user only wants a quick read, skip the questions, analyse what was given and mark what is missing.

## Steps

1. **Gather.** Map the inputs to the output sections and ask only for missing required items. Keep each question's metric as the tool reports it and never mix or convert scales: favourability, mean scores and eNPS are reported and compared separately (definitions in the output).
2. **Protect small groups first.** Apply the minimum group size (default 5, or the user's number) to every figure: scores, participation, comments and themes. Combine a smaller group with a similar one if together they reach the threshold; otherwise show "fewer than [5] responses" and leave its results out. Also leave out figures that let readers work out a small group by subtraction (the total plus every team but one, or overlapping cuts such as "Sales" and "Sales, London"), and cross two breakdowns (team × tenure) only if every cell meets the threshold. This covers every line of the output, including checks, reconciliations, notes and explanations: once a group is combined or left out, never show its own figure, or the separate figure of a group it was combined with, anywhere else.
3. **Participation.** Response rate = responses ÷ invited, overall and per group above the threshold. Low or falling participation in a group is a finding in its own right (fatigue, low trust or disengagement are possible, not known): say how far the results represent that group, without guessing why.
4. **Scores by question and theme.** List every question with its metric, responses and result. Use theme scores as the tool gives them, or as the simple average of a theme's questions in one metric, labelled as such. Name the highest and lowest results.
5. **Changes since the last survey.** Only when previous results are given and the wording and scale match; otherwise mark "not comparable" and say why. Never claim statistical significance unless the tool provides it, then quote it as given. Call small movements "no clear change", using an editable rule of thumb (default: under 5 points for favourability, under 10 for eNPS, under 0.2 on a 5-point mean), and treat moves in small groups with extra caution.
6. **Differences between groups.** Compare each group above the threshold with the company result in the same metric, with the same rule for small gaps. Describe differences neutrally, never as a verdict on a team or its manager. Use diversity or other sensitive breakdowns only when the user provides them already aggregated and at or above the threshold, with the legal flag in Limits.
7. **Comment themes.** Group comments into themes, count how many raised each (as given, or your count, labelled) and paraphrase them in neutral words. No verbatim quotes, not even short ones; remove names, roles, teams, tenure, locations, rare characteristics, specific incidents and distinctive phrasing. Themes from a group below the threshold go into the company-wide themes without the group label.
8. **Screen out disclosures.** Comments disclosing harassment, discrimination, a safety risk, a threat or a risk to someone's wellbeing stay out of the analysis; flag them only in the notes for the user, without detail (see Limits). A broad pattern, such as several people not feeling safe to speak up, can be a theme in neutral words; a specific incident never is.
9. **Likely drivers to explore.** Look for associations in the given data: results that are low in the same groups, move together between surveys or echo a comment theme (for example "teams with low workload scores also have low intent to stay"). Write each as a hypothesis with its evidence and how strong it is, never as a cause. Report a driver or correlation analysis only if the tool provides it, and don't present eyeballed patterns as statistics. Suggest how to test each: focus groups, a follow-up pulse question, team conversations, or related HR data such as leavers by team (`attrition-review`).
10. **Priority areas, at most 3.** Weigh impact (how many people, and links to intent to stay or wellbeing), how low or declining the result is, and feasibility (within the company's control, time, cost). For each give the reasoning, an `[owner: role]` placeholder and one concrete next step, usually testing the hypothesis or co-designing actions with employees. Leadership decides the actions.
11. **Hand-offs.** Fill the short sections for `survey-summary` (themes in plain words, action placeholders) and `hr-dashboard` (headline metrics with definitions).
12. **Check and offer adjustments.** Run the anonymity and bias checks in Good practice and list every placeholder. Suggest charts in words (for example a bar chart of themes sorted by result, or a grid of groups × themes with values written in), offer the tables as a CSV block if the environment allows, and offer a slide version or the employee summary with `survey-summary`.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Pulse analysis: [survey name] · [month and year]

**Audience:** [HR / leadership team] · **Metric:** [favourability / mean / eNPS] · **Minimum group size:** [5] · **Sources:** [tool export, comment themes]

**Summary:** [3–4 lines: participation, strongest and weakest areas, clearest change, top priority]

### Participation
| Group | Invited | Responses | Response rate | Note |
|---|---|---|---|---|
| Company | [N] | [n] | [%] | [previous rate, if given] |
| [Group] | [N] | [n, or "fewer than 5"] | [%, or "not reported"] | [low or falling participation] |

### Scores by question and theme
| Theme | Question | Metric | Responses | Result | Previous | Change |
|---|---|---|---|---|---|---|
| [Theme] | [Short label] | [% favourable / mean / eNPS] | [n] | [value] | [value, or "not comparable"] | [+/− value, or "no clear change"] |

**Highest:** [questions or themes] · **Lowest:** [questions or themes]

### Differences between groups
| Group | Responses | [Theme 1] | [Theme 2] | [Theme 3] | Notable gap vs company |
|---|---|---|---|---|---|
| Company | [n] | [value] | [value] | [value] | |
| [Group] | [n] | [value] | [value] | [value] | [gap, or "no clear difference"] |

[Groups combined or left out to protect anonymity, and a one-line comment on what stands out.]

### Comment themes
| Theme | Comments | Tone | What people said (paraphrased) |
|---|---|---|---|
| [Theme] | [count] | [positive / mixed / negative] | [neutral paraphrase, no identifying details] |

### Likely drivers to explore (hypotheses, not causes)
| Hypothesis | Evidence in the data | Strength | How to test |
|---|---|---|---|
| [Association in neutral words] | [results, groups, themes] | [weak / moderate / strong, and why] | [focus group / follow-up question / HR data] |

### Priority areas
| Priority | Why (impact · result · trend) | Feasibility | Owner | Next step |
|---|---|---|---|---|
| 1. [Area] | [reasoning] | [high / medium / low, and why] | [owner: role] | [one concrete step] |

### Definitions
- **Response rate:** responses ÷ people invited.
- **Favourability:** % of responses in the top [2] options of the [5]-point scale.
- **Mean:** the average answer on the [1–5] scale.
- **eNPS:** % promoters (9–10) minus % detractors (0–6) on a 0–10 scale, from −100 to +100.
- **No clear change:** a movement below [5 points / 10 eNPS points / 0.2], an editable rule of thumb, not a statistical test.

---

### For `survey-summary` (employee-comms)
- **Survey and participation:** [name, dates, n of N, response rate]
- **Key themes in plain words:** [3–5 themes, with supporting results as given]
- **Going well / needs work:** [areas and results]
- **Actions:** [action to confirm: owner] · [by when]
- **Anonymity:** results only for groups of [5] or more; small groups combined or left out; no quotes.

### For `hr-dashboard`
| Metric | This survey | Previous | Change | Definition |
|---|---|---|---|---|
| Response rate | [%] | [%] | [+/−] | Responses ÷ invited |
| [Headline engagement result] | [value] | [value] | [+/−, or "no clear change"] | [tool's definition] |

---

**Notes for you (not for sharing)**
- **Anonymity checks:** [groups combined or left out, details removed, or "none needed"]
- **Needs a different channel:** [disclosures to route, without detail, or "none"]
- **Placeholders and data gaps:** [list, or "none"]
```

Leave out any section without data (for example group differences when there are no breakdowns) rather than filling it.

## Good practice

- **Anonymity first:** never try to identify respondents, de-anonymise small groups or link comments to people, even when leaders ask. Explain that it breaks the promise made to employees and lowers honest participation next time, and offer the aggregate view instead.
- **Honest numbers:** show the number of responses next to every result, use only the user's figures, show the arithmetic for any figure you derive so it can be checked without running code, give no external benchmarks from memory (only ones the user provides, with their source), and state weak results as plainly as strong ones.
- **Inclusive language and bias:** describe groups respectfully and never blame a team, manager or demographic group; don't let a vivid comment or the loudest team stand for everyone, and weigh themes by how often they came up. If results are lower for groups such as part-time, remote or newer staff, frame it as a difference in experience to explore, never a trait of the group.
- **Privacy:** work from aggregated results and ask only for what the analysis needs; never ask for individual special-category data (health, ethnicity, sexual orientation, religion, disability and similar).
- **Accessible output:** real headings and tables, consistent number formats, and charts that never rely on colour alone.

## Limits and escalation

- Rules on survey data (data protection, retention, what employees were told) and, in some countries, works council or employee representative rights on surveys and their follow-up depend on jurisdiction. When the country is known, add one line: "Check local data protection and employee consultation rules for [country/region] before analysing or sharing these results." Do not state legal conclusions.
- With diversity or other sensitive breakdowns, add one line: "This is sensitive data in many countries: use it only aggregated, above the minimum group size and on a lawful basis; check local rules."
- Survey results are not a basis for decisions about any individual employee or manager (performance, pay, promotion, dismissal). If someone plans to use them that way, say so and recommend advice first.
- Disclosures of harassment, discrimination, safety risks, threats or a risk to someone's wellbeing never go in the analysis. Tell the user to handle them through the proper channel (HR, the designated contact or speak-up process, urgent help if someone may be at risk), bearing in mind what the survey promised about anonymity, and to take advice from an employment lawyer or qualified specialist on acting on anonymous disclosures.
- Recommend an employment lawyer, data protection specialist or qualified HR specialist when someone asks to identify respondents or see respondent-level data, when results would be used for decisions about individuals, when a works council or employee representatives may need to be informed or consulted on the survey or the actions, or when the actions include restructuring, pay changes or job losses (announce those with `change-message` in the employee-comms plugin).
