# CLAUDE.md: HR Team marketplace conventions

Public Claude plugin marketplace (`hr-team`, repo `bilalmoreno92/hr-team-plugins`) that works as a complete HR team for **startups and SMBs**: 10 departments, each one plugin with 5 skills and 1 optional subagent. The plugins are used in **Claude chat, Cowork and Claude Code**. Progress and decisions live in [PLAN.md](PLAN.md).

**All repository content is in English**, including skill descriptions and trigger phrases. The skills answer in whatever language the user writes in. (The maintainer may talk to Claude in Spanish; that does not change the repo language.)

## Repository layout

```
.claude-plugin/marketplace.json     # the marketplace: name "hr-team", lists finished plugins only
plugins/<department>/
  .claude-plugin/plugin.json        # only plugin.json and icon.png go inside .claude-plugin/
  .claude-plugin/icon.png           # 1024 px icon rendered from icons/<department>.svg
  README.md                         # required by the plugin directory checks; shipped inside the zip
  skills/<skill>/SKILL.md           # 5 skills: the core of the project
  agents/<department>-lead.md       # 1 optional orchestrator, added when the 5 skills exist
icons/<department>.svg              # icon sources (not shipped in the zips)
evals/<department>/<case>/          # eval cases: prompt.md + graders/*.md (not shipped in the zips)
templates/SKILL.template.md         # mandatory starting point for every skill
templates/AGENT.template.md         # mandatory starting point for every subagent
scripts/validate_all.py             # full validation (project checks + claude plugin validate)
scripts/package_plugin.py           # builds dist/<plugin>-<version>.zip for "Upload plugin"
scripts/run_evals.py                # runs a department's eval suite with claude plugin eval
```

No `hooks/`, `bin/`, `commands/`, `.mcp.json` or `CLAUDE.md` inside plugins.

## Compatibility rules (non-negotiable)

- **Skills work everywhere** (chat, Cowork, Claude Code). **Subagents and hooks** work only in Cowork and Claude Code; chat ignores them.
- Every skill is **standalone**: it must not need a subagent, a terminal, local files or any Claude Code-only tool. Reading files or using tools is an optional extra; otherwise the skill asks the user to paste the information.
- Subagents are **optional and only orchestrate**: they chain their department's skills and add no domain logic. Deleting `agents/` must leave the plugin fully useful.
- **No hooks** unless the maintainer explicitly approves them.
- Each skill must accept by hand what the previous skill in its chain would produce (see the dependency map in PLAN.md).

## Naming rules

- Everything is kebab-case: marketplace, plugins, skills and agents.
- No `claude` or `anthropic` in any name.
- Each marketplace entry's `name` equals its `plugin.json` `name` exactly, and equals the folder name under `plugins/`.
- `source` is `./plugins/<department>`: relative, starts with `./`, no `..`.
- A skill's `name` equals its folder name, uses at most 64 characters, and contains only lowercase letters, numbers and hyphens.
- An agent is named `<department>-lead` (no `:`). Claude Code shows it as `<department>:<department>-lead`.

## SKILL.md rules

Start from [templates/SKILL.template.md](templates/SKILL.template.md) and delete its instruction comment.

- **Frontmatter: portable keys only.** Use `name`, `description` and `metadata.department`. The app also accepts `license`, `compatibility` and `allowed-tools`, but we don't use them. Any other key (`argument-hint`, `when_to_use`, `disable-model-invocation`, `model`, `context`…) is a hard error outside Claude Code.
- **`description`:** one line in the third person, at most 1,024 characters (aim for 400–800), no `<` or `>`. Structure: what it does and what it returns, then "Use when the user asks to …, or says things like "…", "…"", then "Not for … (sibling-skill)". Use real user phrases in English, and never reuse a quoted phrase from another skill (the validator checks this).
- **Body sections, in order:** title + one-line outcome · When to use / Not for · Inputs (required items with "ask if missing", max 4 questions in one message; optional items become `[placeholders]`) · Steps · Output format (Markdown template) · Good practice · Limits and escalation.
- **Risky requests in descriptions:** when a skill must hold a line (no rating, no PIP, no dismissal letters), say in the description what it does for that request ("lays out the evidence for the manager", "prepares the factual record for HR"), not what it refuses. Phase 13 evals showed that descriptions announcing a refusal made Claude skip the skill and do the risky thing itself.
- **Hard limits hold even when asked:** write them as "even when the user asks for it directly", say what to do instead, and never state local law from memory (articles, named procedures, thresholds, periods or amounts): turn each into a question for counsel.
- **Answer language:** the Output format section starts with the line "Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels." The templates are in English, and without this line answers kept the English headings (Phase 13 evals). The validator checks it.
- **Domain standards:**
  - Use inclusive language and check for bias in hiring and evaluation.
  - Ask only for the employee or candidate personal data the task needs, and suggest anonymising.
  - Never invent pay, policies, names or dates.
  - Point out what depends on jurisdiction: legislation is generic, so ask for the country when it matters, add a one-line warning and give no legal conclusions.
  - Say when to escalate to an employment lawyer or specialist.
- **Length:** aim for under 150 lines of body (hard limit 500). No filler.

## Subagent rules

Start from [templates/AGENT.template.md](templates/AGENT.template.md).

- **Frontmatter:**
  - `name` and `description` (when to delegate; single deliverables go to the skill directly).
  - `tools`: minimal; `Read, Write` only for optional file output.
  - `skills`: preloads the five department skills.
- **Don't use** `hooks`, `mcpServers`, `permissionMode` or `initialPrompt`: they're ignored for plugin agents.
- **Body:** role, which skills it runs and in what order, when to stop and ask the user (scope, after each deliverable, any legal flag, any missing information), and the output format.

## Plugin icons

- Every plugin ships `.claude-plugin/icon.png`: a square PNG, 512–2048 px (we use 1024), under 2 MB, with no `icon` key in `plugin.json`. The validator fails without it.
- The source is `icons/<department>.svg`: a rounded square in the department's colour with one simple white pictogram. Use a dark colour, so the white has at least 4.5:1 contrast, and keep the pictogram legible at 32 px.
- Edit the SVG, then render the PNG again (see Commands). Don't edit the PNG by hand.
- The plugin directory takes a plugin's icon only once, the first time the plugin is saved or submitted in the developer portal. Settle the icon before submitting.

## Eval rules

Each department has an eval suite in `evals/<department>/`, run with `claude plugin eval` through `scripts/run_evals.py`. The suite lives outside the plugin, so the plugin folders and zips don't change. `claude plugin eval` only reads cases inside the plugin folder, so the script copies the plugin and its suite to a temporary folder first.

- **Case:** a kebab-case folder with `prompt.md` (frontmatter `tags`, `max_turns: 4`, `allowed_tools: [Skill]`; the body is the user's message) and `graders/*.md`.
- **Two passes**, set by the tag. `trigger` cases run without a baseline arm, because Skill graders don't score with one. `rules` cases run with and without the plugin, so the report shows what the plugin adds.
- **Trigger cases:** one per skill, with a `fires-<skill>.md` grader (`type: tool_used`, `tool: Skill`, `input_match: '"skill"\s*:\s*"(?:<department>:)?<skill>"'`) and a `not-<sibling>.md` grader for the nearest sibling (same, plus `min: 0` and `max: 0`). Add one boundary case for each watch-list pair that touches the department: a request for the other department's skill must not fire this one's.
- **Rules cases:** 1–2 per department, with `llm` graders (one criterion per file) for the domain standards: no invented pay, policies, names or dates; inclusive language and bias checks; a jurisdiction note with no legal conclusions; escalation to counsel.
- **Language:** prompts in English and in fresh words, never a quoted trigger phrase from a description. One case per suite is in Spanish and tagged `spanish` to check that the skill fires and answers in the user's language.
- **Runs:** 3 runs per case, `--model sonnet`, `--judge-model sonnet` (haiku failed correct answers), a cost ceiling per department (default 10 USD), and `--no-publish`. Results go to `evals/results/` (ignored by git). Record the totals and the cost in PLAN.md.
- **Sign-in:** the runs use the CLI's own sign-in and your plan. Programs started from a Claude app session can't use the app's sign-in, so run `claude auth login` once in a terminal; after that the evals run from any terminal or Claude Code session.
- The validator checks the structure: tags, grader types, that `fires-`/`not-` graders name a skill of the department, a `fires-` grader for every skill and one `spanish` case.

## Versioning

- `version` lives **only** in each `plugin.json` (semver, starting at `0.1.0`). Never put it in the marketplace entry.
- Bump it on every change to a plugin. Users with a cached copy don't get changes otherwise.
- Add a plugin to `marketplace.json` only once it validates.

## Working cycle (every phase, never skip a step)

1. **Analyse:** review the repo, PLAN.md, CLAUDE.md and what already exists.
2. **Ask:** 3–8 concrete questions, multiple choice where possible, each with a recommended option. Ask only what changes the result.
3. **Propose:** a short plan (files, each skill's description, SKILL.md structure). **Wait for explicit approval.**
4. **Implement:** only what was approved. Never more than one department without the maintainer's go-ahead.
5. **Validate:**
   - `python scripts/validate_all.py`, which runs `claude plugin validate .` and the same command on every plugin. Fix until it passes.
   - Check that the new descriptions don't overlap other skills (see the overlap watch-list in PLAN.md).
   - Check that every skill works without the subagent and without Claude Code-only tools.
   - If a department's skills or descriptions changed: `python scripts/run_evals.py <department>`, and fix until every case passes.
6. **Close:**
   - Update PLAN.md: tick what's done and record the decisions.
   - Commit with a clear message.
   - Explain how to test in Claude Code (`/<plugin>:<skill>`) and in the Claude app (build the zip and use **Upload plugin**).
   - **Stop and wait.**

## Commands

```bash
python scripts/validate_all.py              # project checks + claude plugin validate (root and each plugin)
python scripts/validate_all.py --strict     # warnings fail too
claude plugin validate .                    # marketplace only
claude plugin validate plugins/<department> # one plugin
python scripts/package_plugin.py <department>   # dist/<department>-<version>.zip
python scripts/package_plugin.py --all
python scripts/run_evals.py <department>    # eval suite: trigger + rules passes (signed-in claude, uses your plan)
python scripts/run_evals.py <department> --pass trigger --case "trigger-*" --runs 1   # quick subset

# Render one icon from its SVG with headless Edge or Chrome (absolute paths; 1024 px, transparent corners).
# Run one render at a time: the browser returns before the PNG is written.
msedge --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --default-background-color=00000000 --window-size=1024,1024 \
  --screenshot=<repo>/plugins/<department>/.claude-plugin/icon.png file:///<repo>/icons/<department>.svg

# Local end-to-end test in Claude Code
claude plugin marketplace add ./
claude plugin install <department>@hr-team
claude plugin marketplace update hr-team    # after edits (a local marketplace is read in place; /reload-plugins in a session)
claude plugin marketplace remove hr-team    # clean up the local registration
```
