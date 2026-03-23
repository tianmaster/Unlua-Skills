# UnLua Routing Rules

Use this skill first when the user does not already know which UnLua workflow applies.

## Route To `unlua-project-context`

- The user asks where code should live.
- The user asks which directory or module should own a feature.
- The user needs the source of truth for project structure, docs, or plugin modules.

## Route To `unlua-binding`

- The user asks how to bind a Blueprint or C++ class to Lua.
- The user mentions `GetModuleName`, `UnLuaInterface`, `Initialize`, or a module path.
- The user says a bound object does not execute Lua lifecycle functions.

## Route To `unlua-cpp-interop`

- The user asks how Lua calls a UFUNCTION or how C++ calls back into Lua.
- The user mentions `Call`, `CallTableFunc`, static export, `FLuaFunction`, or Build.cs dependencies.
- The user is designing a bridge layer between gameplay C++ and Lua modules.

## Route To `unlua-debugging`

- The user reports that a binding exists but does not work.
- The user needs logging, debugger setup, or symptom-to-fix triage.
- The user mentions hot reload, stale callbacks, event queues, dead loops, or callback loss.

## Repository Source Hints

- Core docs: `Docs/CN/UnLua_Programming_Guide.md`, `Docs/CN/API.md`, `Docs/CN/Debugging.md`
- Tutorials: `Content/Script/Tutorials/*.lua`
- Runtime patterns: `Plugins/UnLua/Content/Script/UnLuaAsyncEventManager.lua`
- Behavior boundaries: `Plugins/UnLuaTestSuite/Source/UnLuaTestSuite/Private/Specs/*.spec.cpp`