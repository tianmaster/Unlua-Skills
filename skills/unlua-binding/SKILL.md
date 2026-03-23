---
name: unlua-binding
description: Bind Blueprint or C++ objects to Lua modules in an UnLua project. Use when implementing or fixing UnLuaInterface, GetModuleName, module paths under Content/Script, lifecycle entry points, dynamic binding, or Blueprint event overrides.
---

# Version Target
- UE5+ with the latest UnLua community release.

# Quick Start
- Bind static objects by implementing `UnLuaInterface` and returning a Lua module path.
- Bind runtime-spawned actors or objects with a module path passed during creation.
- Treat the Lua module path as relative to `Content/Script` and use dot separators.

# Binding Flow (C++ internals)
1. Object creation triggers `TryToBindLua` in the UnLua runtime.
2. The runtime checks whether the object's class implements `IUnLuaInterface`.
3. `GetModuleName()` is called via `ProcessEvent` to obtain the dot-separated module path.
4. `require(ModuleName)` loads the Lua file.
5. A Lua instance is created with `NewLuaObject` and tracked internally.
6. If the Lua module defines `Initialize`, it is called immediately after binding.

# Workflow
- Identify the binding mode:
  - static binding for Blueprint or C++ classes that implement `UnLuaInterface`
  - dynamic binding for spawned actors via `SpawnActor(Class, Transform, ..., ModuleName)` or `NewObject` flows
- Verify the module path first.
- Verify the Lua file exists in `Content/Script` and returns `UnLua.Class()`.
- Verify the object reaches its expected lifecycle entry.

# Project Rules
- Module paths are relative to `Content/Script`, dot-separated, no file extension.
- Every Lua module file must end with `return UnLua.Class()` (or a table returned by it).
- `GetModuleName_Implementation` in C++ must return a `TEXT("Dot.Separated.Path")`.
- Lifecycle entry points for UE-bound objects:
  - `ReceiveBeginPlay` / `ReceiveEndPlay`
  - `Initialize` / `Destruct`
  - `Construct` (for UserWidgets)
- Call Super explicitly: `ClassName.Super.ReceiveBeginPlay(self)`.
- Match folder structure between Blueprint ownership and Lua module placement.
- Prefer tutorials as the canonical baseline before inventing a new binding style.

# Anti-Patterns
- Returning a slash-separated path from `GetModuleName` (use dots).
- Returning a path relative to `Content` instead of `Content/Script`.
- Forgetting `return UnLua.Class()` at the end of the Lua file.
- Using static binding for objects created via runtime spawn.
- Omitting the Super call in overridden lifecycle functions.
- Registering delegates in `ReceiveBeginPlay` without removing them in `ReceiveEndPlay`.

# Failure Handling
- Symptom: Lua file exists but does not execute.
  - Locate: check `GetModuleName` and the relative module path.
  - Fix: align the returned module path with the file under `Content/Script`.
- Symptom: object is spawned at runtime and static binding never fires.
  - Locate: the object was created through runtime spawn instead of a statically bound class.
  - Fix: switch to dynamic binding and pass the module path during spawn or object creation.
- Symptom: bound object initializes but event override does not run.
  - Locate: verify the event name and whether the event is actually override-capable in UnLua.
  - Fix: copy the pattern from the nearest tutorial or documented example.
- Symptom: lifecycle function fires but Super behavior is missing.
  - Locate: the overridden function does not call `Super`.
  - Fix: add `ClassName.Super.FunctionName(self, ...)` at the appropriate point.
- Symptom: delegate callback fires once then stops.
  - Locate: delegate was added in `ReceiveBeginPlay` but not removed in `ReceiveEndPlay`, causing a stale reference after reload.
  - Fix: always pair `Add` with `Remove` in matching lifecycle functions.

# References
- `references/module-path-rules.md`
- `references/binding-checklist.md`