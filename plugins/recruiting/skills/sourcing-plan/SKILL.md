---
name: sourcing-plan
description: Builds a sourcing plan for one open role from a role brief, job ad or notes, and returns a channel mix, ready-to-paste Boolean search strings, weekly outreach and pipeline targets from simple funnel math, and a check on source diversity. Use when the user asks where or how to find candidates, which channels to use, how many people to contact or how to build a talent pipeline, or says things like "where can we find good data engineers", "write a Boolean search for LinkedIn", "how many candidates do I need to reach out to" or "plan our sourcing for this role". Not for writing the messages themselves (outreach-writer) or reporting on pipeline metrics (hiring-report).
metadata:
  department: recruiting
---

# Sourcing plan

Give a small team a realistic plan for finding candidates for one open role: where to look, what to search, and how many people to reach each week to hire on time.

## When to use

- Deciding which channels to use for a new opening, or why the current ones are not working.
- Writing Boolean or X-ray search strings for LinkedIn, Google or other sites.
- Working out how many people to contact, screen and interview to make a hire by a target date.

Not for: defining the role (use `role-brief`), writing the ad (`job-ad`), writing messages to candidates (`outreach-writer`), or reporting on an existing pipeline (`hiring-report`).

## Inputs

Accept whatever the user has: the output of `role-brief` or `job-ad`, pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Job title, seniority and the 3–5 must-have skills.
2. Location and work model (on-site, hybrid or remote; allowed countries or time zones).
3. Number of hires and target start date.
4. Who will source, and roughly how many hours a week they have.

**Optional.** Use if given; otherwise leave a visible placeholder like `[budget]` or use a stated default.

- Sourcing budget and tools already paid for (job boards, LinkedIn Recruiter, an ATS).
- Channels tried before and what they produced.
- Employer brand assets: careers page, engineering blog, open-source work, events.
- The company's own funnel conversion rates from past hires.
- Typical notice period in the target market and length of the interview process.

If the user only wants a quick draft, skip the questions, use placeholders and the default assumptions below, and say so.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items.
2. **Define the target profile.** Turn the must-haves into searchable signals: current and adjacent job titles, skills and tools, the kinds of companies or projects where this experience is built. Include adjacent and transferable backgrounds, not only identical titles.
3. **Choose the channel mix.** Consider referrals, LinkedIn, communities and meetups, niche job boards, general job boards, GitHub or portfolio sites (only where the role produces public work), alumni and returner programmes, and bootcamps or career-changer networks where relevant. Pick 3–6 channels. For each, say why it fits this role and the effort it takes (low, medium, high). Weight the mix to the sourcer's available hours.
4. **Write 2–4 Boolean strings.** Ready to paste, using `AND`, `OR`, `NOT`, quotes and brackets. Include at least one LinkedIn-style search and one Google X-ray (`site:`) search. Add a short note on how to broaden or narrow each one, and that LinkedIn and other platforms support different operators and limits.
5. **Do the funnel math.** Work backwards from hires to contacts using conversion rates. Use the user's own rates if given; otherwise use the defaults below and label them as editable assumptions, never as benchmarks. Work out the sourcing window: target start date minus notice period minus interview process length. Divide the total by the weeks in that window to get weekly targets. If the window is too short, say so and show the options (more sourcing hours, more channels, later start date).
6. **Check source diversity.** Run the checks under Good practice and report the result.
7. **Offer next steps:** adjust assumptions, more search strings, or hand the target profile to `outreach-writer` for messages.

**Default funnel assumptions** (replace with your own data when you have it):

| Stage | Default rate |
|---|---|
| Contacted → replied | 25% |
| Replied → screened | 50% |
| Screened → interviewed | 50% |
| Interviewed → offer | 25% |
| Offer → accepted | 80% |

Inbound applicants and referrals usually convert differently from cold outreach; if the user has numbers per channel, calculate each separately.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Target profile
- **Titles to search:** [current and adjacent titles]
- **Key skills and tools:** [searchable terms]
- **Where this experience is built:** [types of companies, projects or communities]
- **Transferable backgrounds to include:** [e.g. adjacent roles, career changers]

## Channel mix
| Channel | Why it fits this role | Effort | Share of sourcing time |
|---|---|---|---|
| ... | ... | Low / Medium / High | [%] |

## Boolean searches
**1. [Platform and purpose]**
`[search string]`
*Broaden:* [...] · *Narrow:* [...]

## Funnel and weekly targets
**Assumptions:** [list each rate and whether it is the user's data or a default]
**Sourcing window:** [start date] − [notice period] − [process length] = [N weeks]

| Stage | Total needed | Per week |
|---|---|---|
| Contacted | ... | ... |
| Replied | ... | ... |
| Screened | ... | ... |
| Interviewed | ... | ... |
| Offers | ... | ... |
| Hires | [N] | — |

[One line on whether the plan fits the sourcer's available hours.]

## Source diversity check
- [Finding and recommendation for each check]

**Placeholders to fill:** [list every placeholder left, or "none"]
```

## Good practice

- **No proxies for protected characteristics** in search strings or filters: no age, graduation year, gender, names, photos, nationality, or school prestige lists. Use skills and work evidence instead. If the user asks for one of these filters, explain the bias and legal risk and offer a skills-based alternative.
- **Source diversity:** do not rely on one network. Referrals and the team's own contacts tend to reproduce the current team's profile, so pair them with open channels and communities that reach under-represented groups. Flag it if one channel carries more than half the plan.
- **Inclusive targeting:** consider career changers, returners after a break, and people without a degree when the must-haves allow it. Do not exclude people for career gaps.
- **Privacy:** work only with the role details the plan needs. Do not compile profiles of named individuals; suggest storing only what is needed to contact a candidate, and only for as long as needed.
- **Honest numbers:** show every assumption and the arithmetic, round up, and never present a default rate as an industry fact.

## Limits and escalation

- Rules on contacting passive candidates and storing their data (consent, notice, retention, cold messaging) depend on jurisdiction. When the location is known, add one line: "Check data-protection rules for sourcing and contacting candidates in [country/region]." Do not state legal conclusions.
- Platform terms (for example on scraping or automated messaging) apply: recommend manual searches and the platforms' own tools.
- Recommend an employment or data-protection lawyer, or a qualified specialist, when the plan targets candidates in several countries, involves buying candidate lists or databases, or relies on automated sourcing or screening tools.
