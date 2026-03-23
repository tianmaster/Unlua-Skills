---
name: unlua-debugging
description: Debug and validate UnLua behavior in this repository. Use when a bound object does not execute, a callback or delegate stops firing, a module path does not resolve, debugger attachment fails, hot reload breaks callbacks, or a Lua runtime issue needs symptom-to-fix triage.
---

# Version Target
- UE5+ with the latest UnLua community release.

# Quick Start
- Reproduce the issue with a minimal scene, object, or script.
- Capture the exact expected behavior and the first observed failure.
- Prefer project docs, tutorials, and runtime scripts before changing logic.

# Workflow
- Classify the issue first:
  - binding or module-path issue
  - lifecycle or event issue
  - delegate or callback issue
  - Lua/C++ interop issue
  - debugger or tooling issue
  - hot reload or callback invalidation issue
  - memory leak or weak-reference issue
  - coroutine or async error issue
- Gather the smallest evidence set that can confirm or reject the first hypothesis.
- Use logs, debugger setup, and known-good tutorial equivalents before broad code edits.

# Repository Debug Anchors
- debugger setup: `Docs/CN/Debugging.md`
- API and call stack helpers: `Docs/CN/API.md`
- async event and hot reload patterns: `Plugins/UnLua/Content/Script/UnLuaAsyncEventManager.lua`
- behavior boundaries: `Plugins/UnLuaTestSuite/Source/UnLuaTestSuite/Private/Specs`

# Failure Handling
- Symptom: debugger does not attach.
  - Locate: confirm debugger script, host, port, and `UnLuaExtensions` availability.
  - Fix: follow `Docs/CN/Debugging.md` exactly and verify the socket dependency exists.
- Symptom: delegate or event callback stops firing after reload.
  - Locate: inspect weak-reference storage and callback replacement paths.
  - Fix: verify callback cache update logic and unregister paths before changing business code.
- Symptom: issue only appears after object destruction or UI release.
  - Locate: check weak references, delegate ownership, and lifecycle cleanup.
  - Fix: align with the repository's event and release patterns.
- Symptom: delegate Add/Remove mismatch causes callback leak.
  - Locate: `Add` was called in `ReceiveBeginPlay` but `Remove` is missing from `ReceiveEndPlay`.
  - Fix: always pair delegates symmetrically in matching lifecycle functions.
- Symptom: weak-table referenced object is GC'd and callback crashes.
  - Locate: object was stored only in a `__mode = "v"` or `"kv"` weak table; no strong reference kept.
  - Fix: hold a strong reference for the callback's lifetime, or move the callback to a non-weak storage.
- Symptom: coroutine error is silently swallowed.
  - Locate: `coroutine.resume` was called without checking the return value.
  - Fix: wrap with `xpcall` or check `local ok, err = coroutine.resume(co, ...)` and log `err`.
- Symptom: `require` of a module path silently returns nil.
  - Locate: the module path has a typo, wrong case, or uses slashes instead of dots.
  - Fix: verify path matches a file under `Content/Script` with dot separators and correct case.
- Symptom: event manager callbacks leak across level transitions.
  - Locate: `RegisterEvent` was called but `UnRegisterEvent` or `UnRegisterEventsOfRef` was not called in `ReceiveEndPlay`.
  - Fix: always unregister all events for `self` in the teardown lifecycle function.
- Symptom: hot reload leaves stale module in `package.loaded`.
  - Locate: old module table is still cached; new file changes are not picked up.
  - Fix: set `package.loaded[modulePath] = nil` before re-requiring, or use the engine's built-in hot-reload mechanism.

# Constraints
- Do not mix large refactors with diagnosis.
- Preserve the minimal repro and first failing evidence.
- Prefer a smaller targeted fix over a broad safety rewrite.

# References
- `references/symptom-locate-fix.md`
- `references/debug-sources.md`