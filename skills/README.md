# UnLua Skills

This folder contains the first project-local UnLua skills for GitHub Copilot.

## Goals

- Route common UnLua development requests to the right workflow.
- Prefer project conventions over generic Lua or Unreal advice.
- Keep SKILL.md files short and actionable.
- Move detailed notes and source mappings into `references/`.

## Included Skills

- `unlua-auto-assistant`
  - Entry skill that routes a request to the best UnLua skill.
- `unlua-project-context`
  - Project structure, module boundaries, and source-of-truth files.
- `unlua-binding`
  - Blueprint or C++ binding to Lua modules and module path rules.
- `unlua-cpp-interop`
  - Lua to C++ and C++ to Lua interop patterns.
- `unlua-debugging`
  - Repro, signal capture, and symptom-to-fix troubleshooting.
- `unlua-lua-patterns`
  - Lua advanced language patterns: metatables, weak tables, coroutines, closures, and class inheritance.

## Layout

Each skill uses the same structure:

```text
<skill-name>/
  SKILL.md
  agents/
    openai.yaml
  references/
    *.md
```

## Validate

Run:

```powershell
python .github/skills/scripts/validate_skills.py
```

Expected output:

```text
Validation OK
```

## Authoring Rules

- Keep `SKILL.md` focused on routing, workflow, rules, and failure handling.
- Put large examples, source indexes, and long-form notes into `references/`.
- Match the frontmatter `name` to the folder name exactly.
- Keep descriptions explicit so the agent can discover the skill reliably.
- Prefer references to real project files over generic advice.