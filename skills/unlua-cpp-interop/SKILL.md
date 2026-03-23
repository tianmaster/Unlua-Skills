---
name: unlua-cpp-interop
description: UnLua Lua/C++ interoperability workflow. Use when Lua needs to call UFUNCTIONs, C++ needs to call Lua functions, Build.cs dependencies must be configured, static export is involved, or a bridge layer between gameplay code and Lua modules is being designed.
---

# Version Target
- UE5+ with the latest UnLua community release.

# Quick Start
- Use reflection-backed calls for the default path from Lua into Unreal types.
- Add `UnLua` to Build.cs when C++ needs UnLua integration.
- Add `Lua` as a dependency only when native Lua API access is required from C++.

# Workflow
- Determine the direction first:
  - Lua -> C++ or Unreal API calls
  - C++ -> Lua table or global function calls
- For Lua -> C++, prefer documented UFUNCTION access and explicit handling of output parameters.
- For C++ -> Lua, verify module loading, function ownership, and Build.cs dependencies.
- If performance matters, prefer explicit out-parameter objects over repeated implicit allocations in loops.

# Build.cs Dependencies
- Minimum: `PrivateDependencyModuleNames.Add("UnLua");`
- For native Lua C API access: also add `"Lua"`.
- Core engine modules typically needed: `Core`, `CoreUObject`, `Engine`.
- For UI interop: also add `UMG`.

# API Anchors
- C++ globals: `UnLua::Call`, `UnLua::CallTableFunc`, `UnLua::Get`, `UnLua::Push`, `UnLua::LoadFile`, `UnLua::RunFile`
- C++ types: `FLuaFunction`, `FLuaTable`
- Lua globals: `UE`, `LoadObject`, `LoadClass`, `NewObject`, `RegisterClass`, `RegisterEnum`
- Lua helpers: `GetUProperty`, `SetUProperty`, `UEPrint`
- Lua object model: `UnLua.Class()`

# LuaLib Extensions (available in Lua)
- BaseLib (11): Object, World, Class, Delegate, MulticastDelegate, Array, Map, Set, PrimitiveTypes, FText, Enum
- MathLib (13): FVector, FVector2D, FVector4, FRotator, FQuat, FTransform, FColor, FLinearColor, FIntPoint, FIntVector, FBox, and NetQuantize variants

# Bridge Layer Design
- Keep bridge functions narrow and explicit.
- Protect all callback-based bridges with `xpcall(fn, debug.traceback, ...)`.
- Prefer stable function names over dynamic string composition.
- Keep UObject lifetime ownership clear when Lua stores references.
- For service/RPC patterns: create a Lua base class with `Init`/`Clear` lifecycle, bind RPC client in `Init`, nil-out in `Clear`.

# Failure Handling
- Symptom: C++ cannot call into Lua.
  - Locate: verify Build.cs dependencies and confirm the Lua module or function is loaded.
  - Fix: add `UnLua`, optionally add `Lua`, and copy the known-good pattern from the C++ call tutorial.
- Symptom: Lua call returns unexpected output types.
  - Locate: check whether the function uses out parameters or userdata returns.
  - Fix: use explicit output objects for non-primitive results and loop-sensitive paths.
- Symptom: bridge code works in editor but not in packaged builds.
  - Locate: check startup, module loading, and packaging assumptions.
  - Fix: verify the UnLua environment startup path and avoid editor-only assumptions.
- Symptom: C++ function is not visible from Lua.
  - Locate: the function is missing `UFUNCTION()` macro or the module is not loaded.
  - Fix: confirm `UFUNCTION()` is present and the owning module is in Build.cs.

# References
- `references/interop-patterns.md`
- `references/api-anchors.md`