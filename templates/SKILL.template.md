---
name: skill-name
description: <Verb>s <what it produces> from <typical input>, and returns <main deliverables>. Use when the user asks to <action 1>, <action 2> or <action 3>, or says things like "<real user phrase 1>", "<real user phrase 2>" or "<real user phrase 3>". Not for <nearby task> (<sibling-skill>) or <other nearby task> (<other-sibling-skill>).
metadata:
  department: department-name
---

<!--
HOW TO USE THIS TEMPLATE (delete this comment block in the real skill)

Frontmatter rules (portable across Claude chat, Cowork and Claude Code):
- Allowed keys ONLY: name, description, metadata (license, compatibility and
  allowed-tools are also allowed but we do not use them). Any other key
  (argument-hint, when_to_use, disable-model-invocation, ...) is a hard error
  when the skill is loaded outside Claude Code.
- name: kebab-case, max 64 chars, must equal the folder name, no "claude" or
  "anthropic".
- description: one line, third person, max 1024 chars (aim for 400-800),
  no "<" or ">" characters. Say WHAT it does and WHEN to use it, with real
  user phrases in quotes, then a "Not for ..." clause naming sibling skills.
  Quoted phrases must not be reused in another skill's description.
- metadata.department: the plugin (department) name.

Body rules:
- English. The skill answers in the language the user writes in: keep the
  language line at the top of Output format.
- Under 150 lines when possible (hard limit 500).
- Fully standalone: no dependency on a subagent, terminal, local files or any
  Claude Code-only tool. Files/tools are optional extras; otherwise ask the
  user to paste the information.
- Never invent facts (pay, policies, names, dates): use visible placeholders.
- Ask only for what is missing, in one message, max 4 questions.
-->

# Skill title

One sentence: the outcome this skill delivers and for whom.

## When to use

- Situation 1.
- Situation 2.

Not for: <nearby task> (use `<sibling-skill>`), <other nearby task> (`<other-sibling-skill>`).

## Inputs

Accept whatever the user has: the output of `<upstream-skill>`, pasted notes, or a file if the environment can read one. Extract everything you can before asking anything.

**Required.** If any is missing, ask for all missing items in one message (at most 4 questions):

1. Input 1.
2. Input 2.

**Optional.** Use if given; otherwise leave a visible placeholder like `[placeholder]`.

- Optional input 1.
- Optional input 2.

If the user only wants a quick draft, skip the questions and use placeholders.

## Steps

1. **Gather.** Read the inputs, note what is known, ask only for missing required items.
2. **Step 2.** ...
3. **Step 3.** ...
4. **Offer adjustments.** ...

## Output format

Write the whole answer in the user's language (or the language they ask for), including this template's headings and labels.

```markdown
## Section
[What goes here]
```

## Good practice

- **Inclusive language:** ...
- **Bias:** ...
- **Privacy:** collect only the employee or candidate data needed for the task; suggest anonymising names when they are not needed.

## Limits and escalation

- When this depends on jurisdiction, say so in one line and do not state legal conclusions.
- Recommend an employment lawyer or qualified specialist when <specific trigger>.
