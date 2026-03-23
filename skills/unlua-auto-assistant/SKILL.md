---
name: unlua-auto-assistant
description: Route general UnLua development requests to the right project-local skill. Use when the user asks an UnLua question without naming a specific workflow, or when the request may involve binding, Lua/C++ interop, Lua advanced patterns, project conventions, or debugging.
---

# Version Target
- UE5+ with the latest UnLua community release.
- Do not suggest UE 4.26 or earlier patterns.

# Quick Start
- Treat this as the default entry for UnLua requests in this repository.
- Prefer project-local rules before generic Unreal or Lua advice.
- Route to a domain skill as soon as the primary problem is clear.

# Workflow
- Detect the main request type first:
  - project structure or source-of-truth lookup -> `unlua-project-context`
  - binding Blueprint or C++ objects to Lua -> `unlua-binding`
  - calling across the Lua/C++ boundary -> `unlua-cpp-interop`
  - metatables, coroutines, weak tables, class inheritance, closures, error handling, or module loading patterns -> `unlua-lua-patterns`
  - reproducing or fixing runtime issues -> `unlua-debugging`
- If a request spans two domains, choose one primary skill and one secondary skill.
- If the request is ambiguous, ask one short question and continue after the answer.

# Routing Output
- `primary_skill`
- `secondary_skill`
- `route_confidence`
- `route_reason`
- `source_hint`

# Constraints
- Do not require the user to know skill names.
- Prefer repository-backed facts over assumptions.
- Keep routing deterministic and explain the reason briefly.
- All code examples and recommendations must target UE5+ and latest UnLua.

# Failure Handling
- Symptom: request is too broad.
  - Locate: the request mixes structure, implementation, and debugging.
  - Fix: split the task into stages and pick the first blocking skill.
- Symptom: two skills look equally relevant.
  - Locate: the request crosses binding and interop, or context and debugging.
  - Fix: return a primary skill and a secondary skill with a short reason.
- Symptom: user asks about Lua language features rather than UnLua integration.
  - Locate: the question is about metatables, coroutines, weak tables, or closures.
  - Fix: route to `unlua-lua-patterns` as primary, with the relevant domain skill as secondary.

# References
- `references/routing-rules.md`