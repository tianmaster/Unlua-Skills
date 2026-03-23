# API Anchors

## C++ Side

- `UnLua::Call` — call a global Lua function
- `UnLua::CallTableFunc` — call a function on a Lua table
- `UnLua::Get` — get a value from Lua state
- `UnLua::Push` — push a value onto the Lua stack
- `UnLua::Startup` — initialize the UnLua environment
- `UnLua::Shutdown` — tear down the UnLua environment
- `UnLua::LoadFile` — load a Lua file by path
- `UnLua::RunFile` — load and execute a Lua file
- `FLuaFunction` — C++ wrapper for a Lua function reference
- `FLuaTable` — C++ wrapper for a Lua table reference

## Lua Side

- `UE` — namespace for accessing reflected Unreal types
- `RegisterEnum` — register a Lua enum for C++ visibility
- `RegisterClass` — register a Lua class for C++ visibility
- `GetUProperty` / `SetUProperty` — direct property access
- `LoadObject` — load a UObject by path
- `LoadClass` — load a UClass by path
- `NewObject` — create a new UObject instance
- `UEPrint` — print to the Unreal output log
- `UnLua.Class` — declare a Lua class that can bind to a UObject

## LuaLib Extensions (built-in to UnLua)

### BaseLib (11 modules)

| Library | Purpose |
|---------|--------|
| LuaLib_Object | `LoadObject`, `IsValid`, property access |
| LuaLib_World | `SpawnActor` with Lua module path for dynamic binding |
| LuaLib_Class | Class/enum registration and reflection |
| LuaLib_Delegate | Single-cast delegate binding |
| LuaLib_MulticastDelegate | Multicast delegate `Add`/`Remove`/`Clear` |
| LuaLib_Array | TArray operations |
| LuaLib_Map | TMap operations |
| LuaLib_Set | TSet operations |
| LuaLib_PrimitiveTypes | String, number, bool helpers |
| LuaLib_FText | Localized text operations |
| LuaLib_Enum | Enum value access |

### MathLib (13 types)

| Type | Notes |
|------|-------|
| FVector | 3D vector with full operator support |
| FVector2D | 2D vector |
| FVector4 | 4D vector |
| FRotator | Euler rotation |
| FQuat | Quaternion rotation |
| FTransform | Combined location/rotation/scale |
| FColor | 8-bit RGBA color |
| FLinearColor | Float RGBA color |
| FIntPoint | 2D integer point |
| FIntVector | 3D integer vector |
| FBox | Axis-aligned bounding box |
| FVector_NetQuantize | Network-quantized vector |
| FVector_NetQuantizeNormal | Network-quantized normal |

Primary source: `Docs/CN/API.md`