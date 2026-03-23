# Project Layout

## Root

- `TPSProject.uproject`: Unreal project entry.
- `Source/TPSProject`: project-side C++ code.
- `Content/Script`: Lua scripts loaded by UnLua.
- `Docs/CN`: primary Chinese documentation for behavior and usage.

## Plugin Modules

- `Plugins/UnLua/Source/UnLua`
  - Runtime binding and Lua integration.
- `Plugins/UnLua/Source/UnLuaEditor`
  - Editor helpers, templates, and IntelliSense generation.
- `Plugins/UnLuaExtensions`
  - Optional third-party Lua integrations.
- `Plugins/UnLuaTestSuite`
  - Automated behavior coverage and regression specs.

## Tutorial Surface

- `Content/Script/Tutorials/01_HelloWorld.lua`
- `Content/Script/Tutorials/03_BindInputs.lua`
- `Content/Script/Tutorials/05_BindDelegates.lua`
- `Content/Script/Tutorials/06_NativeContainers.lua`
- `Content/Script/Tutorials/08_CppCallLua.lua`
- `Content/Script/Tutorials/10_Replications.lua`

These files are the fastest path to a known-good example.