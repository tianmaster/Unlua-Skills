---
name: unlua-project-context
description: Repository context skill for UnLua projects on UE5+. Use when the task needs project structure, documentation sources, module ownership, plugin boundaries, tutorial locations, or source-of-truth files before implementation.
---

# Version Target
- UE5+ with the latest UnLua community release.

# Quick Start
- Use this skill before changing code when the correct location is unclear.
- Prefer documented repository structure over inferred architecture.
- Point the user to the narrowest source-of-truth file or folder.

# Project Map (UE5+ Generic)
- Root project: `<ProjectName>.uproject`
- Project C++ module: `Source/<ProjectName>`
- Runtime plugin: `Plugins/UnLua/Source/UnLua`
- Editor plugin: `Plugins/UnLua/Source/UnLuaEditor`
- Optional extensions: `Plugins/UnLuaExtensions`
- Tests: `Plugins/UnLuaTestSuite/Source/UnLuaTestSuite/Private/Specs`
- Lua scripts: `Content/Script` (all Lua modules loaded by UnLua live here)
- Tutorials: `Content/Script/Tutorials`
- Docs: `Docs/CN` and `Docs/EN`

# Typical Lua Module Layout Under Content/Script
- `System/` — framework-level managers, event dispatchers, subsystems
- `Utils/` — shared utilities, math helpers, collection types
- `Config/` — configuration caches and data tables
- `Model/` — data models and state containers
- `Scene/` — level-specific logic and transitions
- `DS/` — dedicated server instances and game modes
- `Modplay/` — gameplay module implementations
- `Core/` — core services, base classes, and common abstractions

# Workflow
- Identify whether the request is about docs, tutorials, runtime scripts, plugin source, or tests.
- Choose the highest-confidence source in this order:
  1. project-local production code
  2. project-local tests
  3. official docs in `Docs/CN`
  4. official tutorials in `Content/Script/Tutorials`
  5. plugin internals when behavior details require it
- If the task is implementation-focused, route to a domain skill after locating the right source files.

# Constraints
- Do not answer repository questions with generic Unreal advice when a project-local source exists.
- Treat `Docs/CN` and `Content/Script/Tutorials` as first-line references for behavior and examples.
- Treat plugin source as authoritative for internals, but not as the first teaching surface.
- All recommendations must target UE5+ and latest UnLua community version.

# Failure Handling
- Symptom: multiple plausible source files exist.
  - Locate: same concept appears in docs, tutorials, and plugin source.
  - Fix: prefer project docs for intent, tutorials for examples, source for internals.
- Symptom: user asks for behavior that spans runtime and editor.
  - Locate: the feature needs both `UnLua` and `UnLuaEditor` modules.
  - Fix: name both modules and clarify which part owns runtime versus tooling.
- Symptom: user references a directory that does not exist in the standard layout.
  - Locate: the path may be project-specific or from an older engine version.
  - Fix: map to the closest standard location and confirm with the user.

# References
- `references/project-layout.md`
- `references/source-map.md`