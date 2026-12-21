# PLAN.md: HR Team implementation plan

Conventions are in [CLAUDE.md](CLAUDE.md). Each phase follows the cycle: analyse → ask → propose → **approval** → implement → validate → close (PLAN.md, commit, test instructions, stop).

## Phase 0: foundation ✅

- [x] Read the official docs (plugins, marketplaces, manifest, skills, subagents, Claude app plugins)
- [x] Base structure: `.claude-plugin/marketplace.json`, `plugins/`, `.gitignore`, `LICENSE` (MIT)
- [x] `README.md`, `CLAUDE.md`, `PLAN.md`
- [x] `templates/SKILL.template.md`, `templates/AGENT.template.md`
- [x] `scripts/validate_all.py`, `scripts/package_plugin.py`
- [x] Pilot: `recruiting` plugin with one skill (`job-ad`), validated end to end

## Phases 1–10: departments ✅

All ten departments are built, validated (`validate_all.py --strict`) and listed in the marketplace, one commit per department. Departments 5–10 were built with one session or subagent per skill or agent, after all their questions were asked up front (2026-12-18).

## Phase 11: release readiness (v0.1.0)

- [x] Cross-department review: all 50 descriptions read side by side against the overlap watch-list; no description changes needed. All 49 links in the dependency map checked (each consumer skill names its producer); the `req-builder` → `role-brief` fields and the 1–4 rating scale match.
- [x] `validate_all.py` now checks that every `<plugin>:<skill>` or `/<plugin>:<skill>` reference in skills, agents, READMEs and PLAN.md exists, and that each agent preloads exactly its department's skills.
- [x] Live test in Claude Code (2.1.352, 2026-12-21): all 10 `<department>-lead` agents run as subagents; each quoted the first step of its 5 skills word for word with no tool use (50/50 preloaded), picked the right first skill and asked at most 4 questions.
- [x] Release workflow: `.github/workflows/release.yml` validates, builds every zip and attaches them to a GitHub Release when a `v*` tag is pushed.
- [x] README: status, release links and release process.
- [x] Push `main` and tag `v0.1.0`.

### Manual checks in the Claude app (maintainer)

All passed (maintainer, 2026-12-21). No README path had to change.

- [x] **Add marketplace:** Customize › Plugins › Add › Add marketplace with `bilalmoreno92/hr-team-plugins`; all 10 departments are listed and install.
- [x] **Upload plugin:** upload one zip from the v0.1.0 release (for example `recruiting-0.2.0.zip`); it installs without errors.
- [x] **Skill menu in chat:** typing `/` shows the skills with their plugin name; one skill runs end to end (for example `job-ad`).
- [x] **"+ › Plugins" path:** the **+** menu in the message box shows a Plugins entry; the README stays as is.
- [x] **Free plan:** a free account can add the marketplace and upload a plugin.
- [x] **Cowork:** `recruiting-lead` ran, confirmed scope, stopped after the role brief and continued to the job ad.

## Phase 12: plugin icons (v0.1.1)

- [x] One icon per department: a rounded square in the department's colour with a white pictogram (recruiting: magnifier with a person; interviews: speech bubbles; onboarding: entry door; employee-comms: megaphone; learning-performance: steps with a star; workforce-planning: org chart; people-reporting: bar chart; offers-and-starts: envelope with a check; policy-handbook: open book; international-hiring: globe). Every colour has at least 4.5:1 contrast with white.
- [x] SVG sources in `icons/<department>.svg`; 1024 px PNGs with transparent corners in `plugins/<department>/.claude-plugin/icon.png`, rendered with headless Edge.
- [x] `validate_all.py` allows `icon.png` in `.claude-plugin/` and fails if a plugin has no icon, if the icon is not a square PNG of 512–2048 px under 2 MB, or if its SVG source is missing.
- [x] CLAUDE.md (layout, icon rules, render command) and README (icon in the departments table) updated; every plugin's patch version bumped.
- [x] Push `main` and tag `v0.1.1`.

## Phase 13: skill evals ✅

Goal: test with `claude plugin eval` that each skill fires on real requests and not on its siblings' (the overlap watch-list), and that answers follow the domain standards. Phase 11 reviewed the descriptions by reading them; this phase runs them. Rules in CLAUDE.md › Eval rules.

- [x] `scripts/run_evals.py`: copies the plugin and its suite to a temporary folder, runs a `trigger` pass (no baseline) and a `rules` pass (with and without the plugin), and writes JSON, HTML and `summary.md` to `evals/results/` (ignored by git).
- [x] `validate_all.py` checks every suite: tags, grader types, `fires-`/`not-` graders that name a department skill, a `fires-` grader per skill and one `spanish` case.
- [x] Pilot suite `evals/recruiting/`: 5 trigger cases, 2 boundary cases (`workforce-planning:req-builder`, `people-reporting:hiring-report`), 2 rules cases (no invented pay, age-coded wording and a jurisdiction note in a job ad; a rejection that gives no reasons and flags biased notes) and 1 Spanish case.
- [x] Recruiting pilot, first run (USD 1.86): 8 of 10 cases passed. `spanish-job-ad` kept the template's English headings in 2 of 3 runs (the judge failed 1). `rules-job-ad-pay-and-wording` failed `jurisdiction-note` in every run although each answer had "Check local job-ad requirements for the UK before publishing": the grader mixed two criteria and the judge read a hedged risk note ("may breach age discrimination rules") as a legal conclusion.
- [x] Fixes: every SKILL.md (all 50) starts Output format with a line telling it to write the whole answer, headings included, in the user's language, and the validator requires it (`templates/SKILL.template.md` too); every plugin's patch version bumped. The jurisdiction grader is split into `jurisdiction-note` and `no-legal-conclusions`, one criterion each.
- [x] Recruiting pilot, second run (USD 1.91): 10 of 10 cases, 30 of 30 runs. Rules pass with vs without the plugin: job ad 1.00 vs 0.67 (no jurisdiction note and age-coded wording kept without it); rejection 1.00 vs 1.00.
- [x] Suites for the other 9 departments (one subagent per department wrote each suite), run and fixed, one commit each. The judge moved from haiku to sonnet after haiku failed correct answers.

Final results (sonnet judge, 3 runs per case; every department passes every case):

| Department | Cases | Runs to pass | Rules: with vs without plugin | Fixes needed |
|---|---|---|---|---|
| recruiting | 10 | 2 | 1.00 vs 0.67 / 1.00 | answer-language line |
| interviews | 9 | 1 | n/a (first run, haiku) | none |
| onboarding | 9 | 5 | 1.00 vs 0.11 / 0.44 | 90-day-plan invented counts |
| employee-comms | 9 | 3 | 1.00 vs 0.11 / 0.00 | change-message drafted dismissal letters and a scoring sheet and quoted law; did not fire on layoffs. survey-summary let one "thinking of leaving" comment through |
| learning-performance | 9 | 6 | 1.00 vs 0.33 / 0.50 | review-prep and feedback-notes did not fire on rating, raise or PIP requests |
| workforce-planning | 10 | 4 | 1.00 vs 0.56 / 0.33 | org-mapper named Dutch legal doctrines; did not always fire on a restructure |
| people-reporting | 10 | 2 | n/a (passed) | small groups leaked through checks and notes; board-summary missed an investor letter |
| offers-and-starts | 10 | 1 | n/a (first run, haiku) | none |
| policy-handbook | 9 | 3 | 1.00 vs 0.22 / 0.00 | case-notes weighed one party's defence |
| international-hiring | 10 | 1 | n/a (first run, sonnet) | none |

Total spend on every eval run in this phase: about USD 83 (single department runs cost USD 2–4).

## Implementation order

Highest value and lowest legal risk first:

1. `recruiting`
2. `interviews`
3. `onboarding`
4. `employee-comms`
5. `learning-performance`
6. `workforce-planning`
7. `people-reporting`
8. `offers-and-starts`
9. `policy-handbook`
10. `international-hiring`

## Checklist by department

Legend: `[x]` done and validated · `[ ]` pending. Each department closes with its `<department>-lead` subagent, then validation and a commit.

### 1. recruiting ✅ (v0.2.0)
- [x] role-brief
- [x] job-ad (pilot, v0.1.0)
- [x] sourcing-plan
- [x] outreach-writer
- [x] candidate-updates
- [x] agent: recruiting-lead

### 2. interviews ✅ (v0.1.0)
- [x] interview-plan
- [x] question-bank
- [x] panel-brief
- [x] note-cleanup
- [x] debrief-summary
- [x] agent: interviews-lead

### 3. onboarding ✅ (v0.1.0)
- [x] welcome-pack
- [x] first-week
- [x] 90-day-plan
- [x] manager-checklist
- [x] buddy-guide
- [x] agent: onboarding-lead

### 4. employee-comms ✅ (v0.1.0)
- [x] company-update
- [x] policy-notice
- [x] faq-writer
- [x] change-message
- [x] survey-summary
- [x] agent: employee-comms-lead

### 5. learning-performance ✅ (v0.1.0)
- [x] skills-gap
- [x] learning-path
- [x] goal-drafter
- [x] review-prep
- [x] feedback-notes
- [x] agent: learning-performance-lead

### 6. workforce-planning ✅ (v0.1.0)
- [x] headcount-plan
- [x] capacity-check
- [x] org-mapper
- [x] budget-note
- [x] req-builder
- [x] agent: workforce-planning-lead

### 7. people-reporting ✅ (v0.1.0)
- [x] hr-dashboard
- [x] hiring-report
- [x] attrition-review
- [x] pulse-analysis
- [x] board-summary
- [x] agent: people-reporting-lead

### 8. offers-and-starts ✅ (v0.1.0)
- [x] offer-packet
- [x] approval-tracker
- [x] reference-prep
- [x] start-checklist
- [x] day-one-plan
- [x] agent: offers-and-starts-lead

### 9. policy-handbook ✅ (v0.1.0)
- [x] policy-draft
- [x] handbook-update
- [x] leave-guide
- [x] counsel-flags
- [x] case-notes
- [x] agent: policy-handbook-lead

### 10. international-hiring ✅ (v0.1.0)
- [x] location-brief
- [x] start-dependencies
- [x] relocation-plan
- [x] visa-questions
- [x] counsel-brief
- [x] agent: international-hiring-lead

## Dependencies between skills

`A → B` means B can use A's output. **Every skill must also accept the same information pasted by hand**, so none of these links is mandatory.

**Hiring chain**
- workforce-planning: `capacity-check` → `headcount-plan` → `budget-note`; `org-mapper` → `headcount-plan` → `req-builder`
- `req-builder` → recruiting: `role-brief` → `job-ad` → `sourcing-plan` → `outreach-writer`
- `role-brief` → interviews: `interview-plan` → `question-bank` → `panel-brief`
- interviews: `note-cleanup` → `debrief-summary`
- recruiting: pipeline status → `candidate-updates` (also uses `debrief-summary` for outcomes)

**Offer to start**
- `debrief-summary` → offers-and-starts: `offer-packet` → `approval-tracker`
- `role-brief` + `debrief-summary` → `reference-prep`
- accepted offer → `start-checklist` → `day-one-plan`
- `location-brief` → international-hiring: `start-dependencies` → `start-checklist` (for cross-border hires)

**Onboarding and growth**
- `day-one-plan` → onboarding: `welcome-pack` → `first-week` → `90-day-plan`
- `start-checklist` → `manager-checklist`; `first-week` → `buddy-guide`
- `90-day-plan` → learning-performance: `goal-drafter` → `review-prep` → `feedback-notes`
- `role-brief` or `capacity-check` → `skills-gap` → `learning-path`

**Policy and comms**
- policy-handbook: `policy-draft` → `counsel-flags` → `handbook-update`; `case-notes` → `counsel-flags`
- `policy-draft` or `leave-guide` → employee-comms: `policy-notice` → `faq-writer`
- `company-update` / `change-message` → `faq-writer`

**International**
- `location-brief` → `relocation-plan`; `visa-questions` → `counsel-brief`

**Reporting**
- people-reporting: `hiring-report`, `attrition-review` and `pulse-analysis` → `hr-dashboard` → `board-summary`
- `pulse-analysis` → employee-comms: `survey-summary`

## Overlap watch-list (keep descriptions clearly separate)

| Pair | Boundary |
|---|---|
| `survey-summary` vs `pulse-analysis` | `pulse-analysis` analyses the data for HR and leaders. `survey-summary` communicates the results to employees. |
| `hr-dashboard` vs `board-summary` | Dashboard = recurring metrics for HR and leaders. Board summary = narrative for the board or investors. |
| `hiring-report` vs `candidate-updates` | Report = aggregate pipeline metrics. Updates = messages to individual candidates. |
| `start-checklist` vs `start-dependencies` | Start checklist = generic pre-start tasks. Start dependencies = cross-border blockers (permits, entity, payroll). |
| `counsel-flags` vs `counsel-brief` | Flags = list legal risks in a policy or case. Brief = prepare questions and context for an immigration or international lawyer. |
| `policy-draft` vs `leave-guide` vs `handbook-update` | Draft = a new policy. Leave guide = employee-facing explainer for leave types. Handbook update = changes to an existing handbook. |
| `review-prep` vs `feedback-notes` | Review prep = prepare a formal performance review. Feedback notes = ongoing, informal feedback. |
| `capacity-check` vs `skills-gap` | Capacity = workload versus people. Skills gap = abilities versus needs. |
| `role-brief` vs `req-builder` | Req builder = approval request for a new headcount. Role brief = what the role is and who to hire. |
| `policy-notice` vs `change-message` | Policy notice = announcing a policy. Change message = announcing an organisational or process change. |
| `first-week` vs `day-one-plan` | Day-one plan = the logistics of the first day (offers-and-starts). First week = the new hire's agenda for days 1–5 (onboarding). |

## Decisions made

| Date | Decision |
|---|---|
| 2026-12-18 | Marketplace `hr-team`, repo `bilalmoreno92/hr-team-plugins`, MIT licence. |
| 2026-12-18 | **All content in English**, including descriptions and trigger phrases. Skills answer in the user's language. |
| 2026-12-18 | Audience: startups and SMBs (10–500 employees, small or no HR team, managers doing HR work). |
| 2026-12-18 | Legislation: generic. Skills ask for the country when it matters, flag what depends on jurisdiction and recommend counsel. No default country. |
| 2026-12-18 | Architecture: one plugin per department, 5 standalone skills + 1 optional `<department>-lead` subagent that only orchestrates. No hooks. |
| 2026-12-18 | Order: value high / legal risk low (see above). Pilot = `recruiting:job-ad`. |
| 2026-12-18 | SKILL.md frontmatter limited to portable keys (`name`, `description`, `metadata`). The Claude app rejects other keys. |
| 2026-12-18 | `version` only in `plugin.json`, semver, bumped on every plugin change. Plugins are listed in the marketplace only when they validate. |
| 2026-12-18 | Scripts in Python (standard library only) for cross-platform use. |
| 2026-12-18 | Each plugin ships its own `README.md`: required by the plugin directory checks, and the zip doesn't include the root README. |
| 2026-12-18 | Departments are built by parallel sessions, one per skill or agent, in the shared checkout. Descriptions are fixed in the approved proposal so trigger phrases never collide; the parent session integrates, validates and makes one commit per department. |
| 2026-12-18 | recruiting: `role-brief` returns brief + interview scorecard (reused by `interview-plan`); salary band only as a placeholder. |
| 2026-12-18 | recruiting: `sourcing-plan` covers channels, Boolean strings and funnel math; conversion rates are editable defaults, never benchmarks. |
| 2026-12-18 | recruiting: `candidate-updates` rejections are generic by default; 1–2 criteria-based feedback points only on request, with bias check and legal warning. |
| 2026-12-18 | interviews: `question-bank` writes behavioural and situational questions with probes and 1–4 anchors (same scale as `role-brief`); technical skills get work-sample ideas only, no deep discipline-specific questions. |
| 2026-12-18 | interviews: work samples in `interview-plan` are optional and bounded: only if they assess a scorecard competency, at most 2–3 h or a live session, with an alternative, paid if long, never real company work. |
| 2026-12-18 | interviews: `note-cleanup` removes irrelevant or biased remarks from the clean notes and lists them separately for review; ratings and recommendations are copied exactly, never inferred. |
| 2026-12-18 | interviews: `debrief-summary` summarises and never decides: no verdict, overall score or ranking; offers a decision-meeting agenda instead. The `interviews-lead` agent never recommends the hire either. |
| 2026-12-18 | onboarding: `welcome-pack` = pre-start welcome email (manager by default, or a founder) + reusable welcome guide; first-day logistics stay in `day-one-plan`. |
| 2026-12-18 | onboarding: `90-day-plan` is shared by manager and new hire; probation is handled only when the user mentions it (align dates, one-line warning, no rules). |
| 2026-12-18 | onboarding: `manager-checklist` covers only the manager's own people actions to day 90; admin, IT, contract and payroll belong to `start-checklist`. |
| 2026-12-18 | onboarding: `buddy-guide` = guide for the buddy + message introducing the buddy to the new hire. |
| 2026-12-18 | employee-comms: `company-update` = full all-staff update + short team-chat version; policy or organisational news is flagged and moved to its own skill. |
| 2026-12-18 | employee-comms: `change-message` covers layoffs, restructuring and pay changes only behind a prominent legal-review flag (consultation, notice); it never drafts individual notices, selection criteria or settlement terms. |
| 2026-12-18 | employee-comms: `survey-summary` never reports groups below a minimum size (default 5, editable), never quotes comments verbatim and keeps disclosures out of the summary. |
| 2026-12-18 | employee-comms: `faq-writer` = employee FAQ + manager-only Q&A; unanswered questions become `[answer needed from: owner]`, never guesses. |
| 2026-12-18 | learning-performance: `goal-drafter` writes SMART goals by default and OKRs only when the company uses them: 3–5 performance goals + 1 development goal. |
| 2026-12-18 | learning-performance: `review-prep` has a manager mode and a self-assessment mode and never proposes a rating, score, ranking or pay outcome. |
| 2026-12-18 | learning-performance: `feedback-notes` uses situation-behaviour-impact and stops at serious performance, conduct or health issues; no PIPs, warnings or disciplinary notes anywhere in the plugin. |
| 2026-12-18 | learning-performance: `learning-path` names specific courses, books or providers only when the user gives them or the environment can search and cite a source. |
| 2026-12-18 | learning-performance: `skills-gap` takes current levels only from given evidence (0–4 scale), ranks skills not people, and keeps individual rows for the person and their manager. |
| 2026-12-18 | workforce-planning: `budget-note` calculates only with salaries, on-cost rates and FX rates the user provides; missing figures stay as placeholders inside the formulas, never country rates from memory. |
| 2026-12-18 | workforce-planning: `org-mapper` returns a Markdown tree, a roles table and optional Mermaid code; span-of-control thresholds are editable guidance; future state stays at role level and flags any removed or materially changed role as possible restructuring. |
| 2026-12-18 | workforce-planning: `capacity-check` works at team or role level by default, individual only with per-person data the user gives, and is never used to monitor, score or rank people. |
| 2026-12-18 | workforce-planning: `headcount-plan` covers 12 months by quarter with must/should/could priorities and no costs; an alternative scenario only on request; internal mobility first. |
| 2026-12-18 | workforce-planning: `req-builder` is one page for one role and hands off to `recruiting:role-brief` with the same field names; backfills never mention the leaver's performance or reasons. |
| 2026-12-18 | people-reporting: all skills output Markdown tables + metric definitions + commentary (CSV block if the environment allows, charts described in words), never depending on running code. |
| 2026-12-18 | people-reporting: all skills apply a minimum group size (default 5, editable) to every cut, including figures that would let readers deduce a small group by subtraction. |
| 2026-12-18 | people-reporting: diversity or other sensitive data is used only when the user provides it already aggregated, with a one-line legal flag; individual special-category data is never requested. |
| 2026-12-18 | people-reporting: metric definitions (time to hire/fill, attrition, average headcount, eNPS, participation) are shared across `hiring-report`, `attrition-review`, `pulse-analysis`, `hr-dashboard` and `board-summary`; no external benchmarks from memory. |
| 2026-12-18 | people-reporting: `pulse-analysis` frames drivers as hypotheses, never causal claims, and never tries to identify respondents; it hands off to `employee-comms:survey-summary`. |
| 2026-12-18 | offers-and-starts: `offer-packet` returns an offer summary, call script, offer letter draft under a standing HR/legal-review banner and counter-offer guidance with a pay equity check (band and peers only from data given; no salary-history basis where restricted); it never drafts the employment contract or contractual clauses. |
| 2026-12-18 | offers-and-starts: `reference-prep` runs only with the candidate's explicit consent and only with referees the candidate names; no backdoor references; a negative reference is checked against other evidence before it counts. |
| 2026-12-18 | offers-and-starts: `start-checklist` covers single-country pre-start admin with owners and dates; country-specific documents and deadlines stay as placeholders; cross-border hires stop and go to `international-hiring:start-dependencies`. |
| 2026-12-18 | offers-and-starts: `day-one-plan` covers first-day logistics only and points to `onboarding:first-week` for the agenda; it never asks for ID or bank details by email. |
| 2026-12-18 | offers-and-starts: `approval-tracker` uses only the company's own approval chain (a proposed chain is marked `[to confirm]`) and works back the latest approval dates from the start date. |
| 2026-12-18 | offers-and-starts: the `offers-and-starts-lead` agent shows the standard offer-letter review banner without stopping; extra legal flags, problem references, failed checks and cross-border hires are hard stops. |
| 2026-12-18 | policy-handbook: no skill states statutory minimums, legal figures or legal conclusions; every point that depends on law is a `[check local law: …]` placeholder, and drafts carry a "Draft — not legal advice" banner. |
| 2026-12-18 | policy-handbook: `policy-draft` drafts any policy from the company's own choices, listing undecided points under "Decisions to make" and ending with the local-law checks for counsel; high-risk topics get a stronger review note. |
| 2026-12-18 | policy-handbook: `leave-guide` explains only the company's own leave policy text (it stops and offers `policy-draft` if there is none) and never calculates or describes statutory leave from memory. |
| 2026-12-18 | policy-handbook: `case-notes` records a neutral, sourced chronology and evidence list and never decides: no findings of guilt, credibility judgements, sanctions or outcome, warning or dismissal letters. |
| 2026-12-18 | policy-handbook: `counsel-flags` spots issues for an employment lawyer (flags, facts, questions, "do not do yet") and turns "is this legal?" into a question for counsel. |
| 2026-12-18 | policy-handbook: the `policy-handbook-lead` agent always stops after `counsel-flags` until counsel has reviewed or the user explicitly continues, and stops at once on urgent flags. |
| 2026-12-18 | international-hiring: no skill states a country's employment, tax, social security, payroll or immigration facts from memory; each becomes a question or placeholder unless the user provides it or a searched source is cited. |
| 2026-12-18 | international-hiring: `location-brief` compares employer of record, own entity and contractor in general terms only, with a contractor misclassification warning, and never asks for nationality. |
| 2026-12-18 | international-hiring: `visa-questions` prepares facts, documents and questions for an immigration lawyer and never assesses eligibility or ranks routes. |
| 2026-12-18 | international-hiring: `start-dependencies` tracks only cross-border blockers and gives no start date while a critical lead time is unknown; once blockers clear it hands off to `offers-and-starts:start-checklist`; it also takes the start-date blockers of a relocation. |
| 2026-12-18 | international-hiring: the `international-hiring-lead` agent always stops after `counsel-brief` until counsel answers or the user explicitly continues, and stops at once on urgent flags (work without permission, refused or expiring permits, sanctions, permanent establishment). |
| 2026-12-18 | Write repo files with LF line endings (Python `write_text` on Windows produces CRLF; use bytes or `newline="\n"`). |
| 2026-12-21 | Releases: pushing a `v*` tag runs `.github/workflows/release.yml`, which validates, builds every plugin zip and attaches them to a GitHub Release. The tag is the marketplace release number; plugin versions stay independent in `plugin.json` (0.x for now). |
| 2026-12-21 | First release `v0.1.0`. Plugin icons and the `hr-team-all` bundle are deferred. |
| 2026-12-21 | Claude app checks (marketplace, upload, `/` menu, "+ › Plugins", free plan, Cowork) are done by the maintainer from a checklist in PLAN.md; README fixes follow in their own commit. |
| 2026-12-21 | Plugin icons: `.claude-plugin/icon.png` in every plugin (auto-detected, no `icon` key in `plugin.json`); 1024 px PNG from an SVG source in `icons/`. A coherent set: same rounded square, one colour and one white pictogram per department. The validator requires the icon and its source. |
| 2026-12-21 | Icons are rendered with headless Edge or Chrome, not resvg: npm's security policy here blocks resvg's native binary. No image dependency is added to the repo. |
| 2026-12-21 | The plugin directory takes an icon only once, the first time a plugin is saved or submitted in the developer portal: settle the icon before submitting a plugin. |
| 2026-12-21 | Phase 13: evals with `claude plugin eval`, piloted on recruiting before the other 9 departments. They test triggering (each skill fires, its nearest sibling doesn't, and the watch-list boundaries hold) plus 1–2 domain-rule cases per department; no full output-quality rubric. |
| 2026-12-21 | Eval cases live in `evals/<department>/` at the repo root, not inside the plugin: `claude plugin eval` rejects an eval dir outside the plugin root, so `scripts/run_evals.py` evaluates a temporary copy. Shipped plugins and zips don't change. |
| 2026-12-21 | Eval runs: 3 per case, `--model sonnet`, `--judge-model haiku`, 10 USD ceiling per department, run locally only (no CI, no API key in GitHub), reports kept local (`--no-publish`) and summarised in PLAN.md. Prompts in English plus one Spanish case per department. Failures are fixed within the phase, with a version bump for any changed plugin. |
| 2026-12-21 | Programs started from a Claude app session can't use the app's sign-in (`claude plugin eval` reports `auth_failed`). After the maintainer runs `claude auth login` once, the CLI has its own sign-in and the evals run from any terminal, including a Claude Code session. |
| 2026-12-21 | Every skill answers fully in the user's language: the Output format section starts with a fixed language line (checked by the validator), because the English templates leaked English headings into Spanish answers. |
| 2026-12-21 | Eval llm graders hold exactly one criterion each. A hedged risk flag ("may", "can create legal risk") plus advice to check local rules is not a legal conclusion. |
| 2026-12-21 | Eval judge: sonnet, not haiku. Haiku failed answers that met the criterion (a fully Spanish answer, an anonymity note quoted word for word, a plan with no figures); sonnet costs a few tenths of a dollar more per department. |
| 2026-12-21 | Descriptions of skills that hold a hard line say what the skill does for the risky request, not what it refuses (CLAUDE.md › SKILL.md rules). Hard limits apply "even when the user asks for it directly", and no skill states local law from memory. |
| 2026-12-21 | Plugin versions were bumped once for Phase 13 (recruiting 0.2.2, the rest 0.1.2); later Phase 13 skill fixes ride on that bump because nothing was pushed in between. |
| 2026-12-18 | Subagent `skills:` lists plugin skills as `<plugin>:<skill>` (e.g. `recruiting:job-ad`): exact match in the CLI lookup; the bare name also resolves but loses to a same-named user or project skill. |

## Open questions

- [x] **Subagent `skills:` format:** use `recruiting:job-ad` (see Decisions). Confirmed by the Phase 11 live test: every agent had its five `<plugin>:<skill>` skills preloaded. (Checked through app subagents; a headless `claude --debug` run could not sign in from the app session.)
- [x] **"+ › Plugins" path in Claude chat:** confirmed in the app (Phase 11 manual checks).
- [x] **Plugin icons:** done in Phase 12 (see Decisions).
- [x] **Distributing zips:** GitHub Action on tag (see Decisions).
- [ ] **"All departments" bundle:** deferred (2026-12-21) until `dependencies` support in the Claude app is confirmed.
- [x] **Free plan:** adding the marketplace and uploading a plugin work on a free account (Phase 11 manual checks); Cowork still needs a paid plan.
