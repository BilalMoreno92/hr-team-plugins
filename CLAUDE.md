# CLAUDE.md: HR Team marketplace conventions

Public Claude plugin marketplace (`hr-team`, repo `bilalmoreno92/hr-team-plugins`) that works as a complete HR team for **startups and SMBs**: 10 departments, each one plugin with 5 skills and 1 optional subagent. The plugins are used in **Claude chat, Cowork and Claude Code**. Progress and decisions live in [PLAN.md](PLAN.md).

**All repository content is in English**, including skill descriptions and trigger phrases. The skills answer in whatever language the user writes in. (The maintainer may talk to Claude in Spanish; that does not change the repo language.)

## Repository layout

```
.claude-plugin/marketplace.json     # the marketplace: name "hr-team", lists finished plugins only
plugins/<department>/
  .claude-plugin/plugin.json        # only plugin.json goes inside .claude-plugin/
  README.md                         # required by the plugin directory checks; shipped inside the zip
  skills/<skill>/SKILL.md           # 5 skills: the core of the project
  agents/<department>-lead.md       # 1 optional orchestrator, added when the 5 skills exist
templates/SKILL.template.md         # mandatory starting point for every skill
templates/AGENT.template.md         # mandatory starting point for every subagent
scripts/validate_all.py             # full validation (project checks + claude plugin validate)
scripts/package_plugin.py           # builds dist/<plugin>-<version>.zip for "Upload plugin"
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

# Local end-to-end test in Claude Code
claude plugin marketplace add ./
claude plugin install <department>@hr-team
claude plugin marketplace update hr-team    # after edits (a local marketplace is read in place; /reload-plugins in a session)
claude plugin marketplace remove hr-team    # clean up the local registration
```
