---
name: org-mapper
description: Maps a company's or team's structure from a list of people and roles, an old org chart or planned changes, and returns a Markdown org tree, a roles table with reporting lines and spans of control, optional Mermaid code for a diagram, and a review of gaps, overloaded managers and single points of failure, for the current or a future state. Use when the user asks to draw, update or design an org chart or reporting lines, or to plan a new structure that merges or removes roles (it flags possible restructuring for an employment lawyer), or says things like "draw our org chart", "map who reports to whom", "show the team structure after the reorg" or "how should we structure the team at 50 people". Not for announcing a structure change (change-message) or deciding which roles to hire (headcount-plan).
metadata:
  department: workforce-planning
---

# Org mapper

Map who reports to whom, today or after a planned change, as an org tree, a roles table and an optional diagram, with a plain review of spans, layers, gaps and single points of failure that leaders can act on.

## When to use

- Drawing or updating an org chart from a list of people and roles, an HRIS export or an old chart.
- Checking reporting lines: managers with too many or too few reports, unclear or dual reporting, roles with no backup, a founder or CEO carrying too much.
- Designing a future structure: a reorg, a team merger or split, planned hires from `headcount-plan`, or a target size.

Not for: announcing a structure change (use `change-message` in the employee-comms plugin), deciding which roles to hire or when (`headcount-plan`), workload versus people (`capacity-check`) or the approval request for one role (`req-builder`). This skill works at role level and never decides who stays, moves or leaves.

## Inputs

Accept whatever the user has: a list of people and roles, an HRIS export or summary, an old org chart (text, table or a description of an image), reorg notes, planned hires from `headcount-plan`, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Scope: the whole company or which team, and the mode: current structure, future structure, or both.
2. Each role and who it reports to. Role titles are enough; names only if the user wants them on the chart.
3. For a future structure: what changes (new, moved, merged, changed or removed roles and teams) and the target date or size.
4. Who will see the result (leaders planning a change, all staff, investors), to decide between names and roles only.

**Optional.** Use if given; otherwise leave a visible placeholder like `[reports to: ?]`. Never invent people, roles, teams, reporting lines or dates.

- Team, location and work model (office, hybrid, remote) for each role.
- Open roles and planned hires, with their target quarter.
- Goals the structure must support (a new product, market or target size), to check for gaps.
- Dotted-line, project, interim or acting reporting, and who covers each critical role when its holder is away.
- Country, and whether there is a works council or union, only if a future structure removes or materially changes a role.

If the user only wants a quick draft, skip the questions: map what is given and mark every unknown line `[reports to: ?]`.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items. If the real question is which or how many roles to add, point to `headcount-plan`; if it is how to announce the structure, to `change-message`.
2. **Clean the list.** Merge different spellings of the same role, otherwise keep the user's titles, and replace gendered titles with neutral ones ("salesperson", not "salesman"; "chair", not "chairman"), saying so. Group identical roles under the same manager ("Engineer ×3").
3. **Build the hierarchy.** One top role, or a founders group. Each role has one solid-line manager; record dotted lines separately, with their purpose. Never guess a missing line: mark it `[reports to: ?]` and add it to open questions. Mark roles as open (approved, not filled) or planned (with quarter).
4. **Count.** Direct reports per manager (solid lines only; open and planned roles counted but shown) and layers from the top role to the deepest role. Check the numbers add up: total roles = top roles + all direct reports.
5. **Write the tree and the roles table.** Roles first, grouped by team, with location and work model if given. Add names only if given and wanted, after the role: "Head of Sales (A. Rivera)".
6. **Write the diagram, if useful.** Offer it as optional text to paste into any tool that renders Mermaid (many wikis, docs and diagram tools). Use `flowchart TD`; IDs `r1`, `r2`… in tree order; every label in double quotes, with no Markdown and any `"` inside a label written as `#quot;`; `-->` from manager to report and `-.->` for dotted lines; open and planned roles with a dashed border. Above about 40 roles, draw the leadership levels plus one diagram per team.
7. **Review the structure.** Thresholds are editable guidance, not rules: state the ones used, and frame findings as questions for the leader, not verdicts.
   - **Span of control:** flag managers with fewer than 3 direct reports (a possible extra layer, unless a player-coach or a team about to grow) and more than about 8 for varied or specialist work, or 12–15 for similar, well-defined work. Weigh remote work and time zones, team experience and how much individual work the manager also carries.
   - **Layers:** flag chains of managers with one report each, and paths much deeper than the rest or than the company's size needs.
   - **Unclear or dual reporting:** roles with no manager or two solid-line managers, dotted lines with no stated purpose, interim or acting arrangements with no end date.
   - **Single points of failure:** critical work that only one role covers with no named backup (payroll, payment approvals, a key client, production systems, a licence holder). Name the role, not the person, and suggest a deputy, cross-training or documentation. If backups weren't given, list it as a question.
   - **Founder or CEO load:** a founder or CEO with many direct reports, acting head of two or more functions, or the only approver for routine decisions.
   - **Gaps against goals:** work the stated goals need that no role owns. Without goals, list only obvious unowned functions, as questions. Hand gaps to `headcount-plan`; don't size them here.
8. **Future state.** Build the proposed structure the same way and compare it with the current one: key figures side by side, and one row per role with its current and proposed manager and the change (new, moved, changed, removed). Stay at role level: never decide or suggest who stays, moves or leaves, and never propose selection criteria. If any role is removed or materially changed (scope, level, pay, hours, location or employer), add the restructuring flag.
9. **Check and offer next steps.** List open questions and every placeholder. Offer a roles-only version for wide sharing, `headcount-plan` for gaps and planned roles, `req-builder` for one new role, and `change-message` (employee-comms plugin) to communicate an approved change.

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

In future-state mode, sections 1–3 show the proposed structure and section 5 is added; the restructuring flag goes on top only when a role is removed or materially changed.

````markdown
> **POSSIBLE RESTRUCTURING: CHECK WITH AN EMPLOYMENT LAWYER BEFORE DECIDING OR ANNOUNCING**
> This proposal [removes / materially changes] [n] roles. In many countries this can require informing or consulting employees or their representatives (works council, union), notice periods and rules on how affected people are chosen. This map is role-level only and decides nothing about individuals. Check the plan for [country/region] with an employment lawyer, then plan its communication with `change-message` (employee-comms plugin).

## Org map: [company or team] ([current / proposed]) · as of [date]

**Roles:** [n] filled, [n] open, [n] planned · **Layers:** [n] · **Sources:** [people list, HRIS export, old chart] · **Share with:** [audience]

### 1. Org tree
- **[Top role]** [(name, if wanted)]
  - **[Manager role]** · [team]
    - [Role] ×[n]
    - [Role] (open)
  - **[Manager role]** · dotted line to [role]: [purpose]
    - [Role] (planned, [quarter])

### 2. Roles table
| Role | Team | Reports to | Direct reports | Status | Location / work model |
|---|---|---|---|---|---|
| [Role] | [team] | [role or reports to: ?] | [n] | [filled / open / planned: quarter] | [if given] |

### 3. Diagram (optional)
Paste into any tool that renders Mermaid; if yours doesn't, use the tree above.
```mermaid
flowchart TD
  r1["Top role"]
  r2["Manager role"]
  r3["Role (open)"]
  r4["Role (planned Q3)"]
  r1 --> r2
  r2 --> r3
  r1 --> r4
  r2 -.-> r4
  classDef open stroke-dasharray: 5 5
  class r3,r4 open
```

### 4. Structure review
**Thresholds used:** span below [3] or above [8] (varied work) / [12–15] (similar work); [other]. Edit them to fit your teams.

| Check | Finding | Roles | Question or suggestion |
|---|---|---|---|
| Span of control | [finding, or "none"] | [roles] | [question or suggestion] |
| Layers | | | |
| Unclear or dual reporting | | | |
| Single points of failure | | | |
| Founder or CEO load | | | |
| Gaps against goals | | | [→ `headcount-plan`] |

### 5. Current vs proposed
| Measure | Current | Proposed |
|---|---|---|
| Roles: filled / open / planned | [n / n / n] | [n / n / n] |
| Layers | [n] | [n] |
| Managers; widest and narrowest span | [n; n and n] | [n; n and n] |
| [Top role] direct reports | [n] | [n] |

| Role | Current manager | Proposed manager | Change |
|---|---|---|---|
| [Role] | [role, or "none (new)"] | [role, or "none (removed)"] | [new / moved / changed: what / removed / no change] |

**Changes:** [n] new · [n] moved · [n] changed · [n] removed

**Open questions:** [reporting lines to confirm, backups, goals, or "none"]
**Placeholders to fill:** [list every placeholder left, or "none"]
````

## Good practice

- **Inclusive language:** neutral role titles, and roles described by the work, not by the person who holds them.
- **Bias check:** design around the work, not the people in the roles today. If the user gives data showing that removed, downgraded or moved roles fall mostly on one group (for example part-time staff, people on leave, one site, or a group protected by law), flag it for HR and legal review. Never ask for age, health, family, ethnicity or other protected data.
- **Privacy:** name and role are the most the chart holds: no pay, performance, health, age or other personal details. Suggest a roles-only version for anything shared widely, and treat a proposed structure with removed or changed roles as confidential to the people planning it.
- **Honest review:** a wide span can work for an experienced team doing similar work, and a narrow one for a player-coach or a growing team; explain the trade-off instead of calling the structure wrong.

## Limits and escalation

- Rules on restructuring, consultation, transfers and changes to employment terms depend on country, contract and any collective agreement. Add one line: "Check consultation, notice and contract rules for [country/region] with an employment lawyer before deciding or announcing." Give no legal conclusions. Never state local law from memory: no named legal procedures or doctrines, article numbers, thresholds, periods or amounts. Turn each such point into a question for the lawyer, written as `[check with employment lawyer: …]`.
- Recommend an employment lawyer before any decision or announcement when:
  - a role is removed, merged or materially changed (scope, level, pay, hours or location);
  - people would move to another legal entity or employer (a new entity, an acquisition, outsourcing);
  - a change alters anyone's employment terms, including a reporting line or job title written into a contract;
  - a works council, union or other employee representatives may have rights to be informed or consulted;
  - people on parental, sick or other protected leave are affected, or the change spans several countries.
- Out of scope: choosing who is affected, individual notices, and grades or pay for new or changed roles (use the company's framework or a compensation specialist). A performance or conduct concern about one person stays off the chart and goes to HR.
