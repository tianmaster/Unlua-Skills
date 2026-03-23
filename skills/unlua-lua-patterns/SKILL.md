---
name: unlua-lua-patterns
description: Lua advanced language patterns for UnLua projects on UE5+. Use when the request involves metatables, operator overloading, weak tables, coroutines, closures, class inheritance via UnLua.Class, xpcall error handling, or module loading and caching.
---

# Version Target
- UE5+ with the latest UnLua community release.
- Lua 5.4 runtime (as bundled with UnLua).

# Quick Start
- Use this skill when the question is about Lua language features used inside an UnLua project.
- Prefer project-verified patterns over textbook examples.
- Route to `unlua-binding` or `unlua-cpp-interop` if the question is really about UE integration, not Lua syntax.

# Workflow
- Identify the Lua feature area:
  - metatables and operator overloading
  - weak tables and GC-aware caching
  - coroutines and async control flow
  - closures and callback factories
  - class inheritance via `UnLua.Class()`
  - error handling with `xpcall`
  - module loading with `require` and `package.loaded`
- Apply the appropriate pattern from the references.
- Verify the pattern works within the UnLua runtime (not standalone Lua).

# Metatables
- Use `__index` for prototype-based inheritance and property lookup fallback.
- Use `rawget`/`rawset` inside `__index`/`__newindex` to prevent infinite recursion.
- Operator overloading: `__add`, `__sub`, `__mul`, `__div`, `__unm`, `__eq`, `__lt`, `__le`, `__tostring`.
- A read-only table pattern uses `__newindex = function() end` to silently block writes.

# Weak Tables
- `__mode = "v"`: values are weak — use for caches where keys are stable identifiers.
- `__mode = "k"`: keys are weak — use for metadata keyed by UObject references.
- `__mode = "kv"`: both weak — use for temporary collision/hit caches.
- Define shared weak-table metatables as reusable constants to avoid per-table overhead.

# Coroutines
- Create with `coroutine.create(fn)`, resume with `coroutine.resume(co, ...)`.
- Always check the return: `local ok, err = coroutine.resume(co, ...)`.
- For safe async flows, wrap the resume in `xpcall`:

```lua
local ok, err = xpcall(coroutine.resume, debug.traceback, co, ...)
if not ok then UEPrint("Coroutine error: " .. tostring(err)) end
```

- Check status with `coroutine.status(co)` before resuming.
- A `"dead"` status means the coroutine has finished or errored.

# Closures and Callbacks
- Use closures to capture context for delayed execution.
- Be cautious of upvalue lifetime: a closure keeps its upvalues alive.
- For callbacks passed to C++ delegates, ensure the closure does not prevent GC of large objects.

# Class Inheritance
- `UnLua.Class()` returns a table that serves as the class prototype.
- Super calls: `ClassName.Super.MethodName(self, ...)`.
- Always `return UnLua.Class()` at the end of the module file.

# Error Handling
- Standard pattern: `xpcall(fn, debug.traceback, arg1, arg2, ...)`.
- For `require` protection:

```lua
local ok, mod = xpcall(require, debug.traceback, "My.Module.Path")
if not ok then UEPrint("require failed: " .. tostring(mod)) end
```

- Never use bare `pcall` without logging — it hides errors.

# Module Loading
- `require("Dot.Separated.Path")` loads from `Content/Script/Dot/Separated/Path.lua`.
- Loaded modules are cached in `package.loaded`.
- To force reload: `package.loaded["My.Module"] = nil` then `require("My.Module")`.
- Wrap `require` in `xpcall` for early error detection.

# Anti-Patterns
- Using `pcall` without logging the error string.
- Storing UObject references in strong tables without cleanup, causing leaks.
- Defining `__index` that calls itself without `rawget`, causing stack overflow.
- Using `coroutine.resume` without checking the boolean return value.
- Forgetting that weak-table entries disappear after GC — do not rely on them for mandatory state.

# Failure Handling
- Symptom: metatable operator is not called.
  - Locate: the metatable was not set on the instance, or the metamethod name is misspelled.
  - Fix: verify `setmetatable(instance, mt)` and the double-underscore prefix.
- Symptom: weak-table entry disappears unexpectedly.
  - Locate: no strong reference holds the object alive.
  - Fix: add a strong reference for the duration the entry must exist.
- Symptom: coroutine stops without error.
  - Locate: `coroutine.resume` returned `false` but the error was not logged.
  - Fix: always capture and log the second return value.

# References
- `references/lua-advanced-patterns.md`
