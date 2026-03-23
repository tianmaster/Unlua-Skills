# Interop Patterns

## Lua -> Unreal API

- Access reflected engine types through `UE` when the namespace is enabled.
- Call UFUNCTIONs directly from Lua.
- For non-primitive outputs, prefer explicit objects in hot paths.

Example baseline:

```lua
local Widget = UE.UWidgetBlueprintLibrary.Create(self, UE.UClass.Load("/Game/Core/UI/UMG_Main_C"))
```

## C++ -> Lua

- Add `UnLua` to Build.cs dependencies.
- Add `Lua` only if native Lua API access is needed.
- Use a tutorial-backed flow before introducing a custom bridge.

Known baseline:

- `Content/Script/Tutorials/08_CppCallLua.lua`

C++ call pattern:

```cpp
// Call a global Lua function
UnLua::Call(LuaState, "MyModule.MyFunction", Arg1, Arg2);

// Call a function on a Lua table
UnLua::CallTableFunc(LuaState, "MyModule", "MyFunction", Arg1);
```

## Bridge Design Guidance

- Keep bridge functions narrow and explicit.
- Prefer stable function names over dynamic string composition.
- Keep UObject lifetime ownership clear when Lua stores references.
- Protect all cross-boundary callbacks with `xpcall`:

```lua
local ok, result = xpcall(bridgeFunction, debug.traceback, arg1, arg2)
if not ok then
    UEPrint("Bridge call failed: " .. tostring(result))
end
```

## Service/RPC Bridge Pattern

For service layers that bridge Lua and C++ (e.g., RPC clients):

```lua
local BaseService = {}

function BaseService:Init(servicePath)
    self.rpcClient = GetRPCClient(servicePath)
end

function BaseService:SendMsg(msgName, reqData, callback)
    local ok, result = xpcall(
        self.rpcClient[msgName],
        debug.traceback,
        self.rpcClient, reqData, callback
    )
    if not ok then
        UEPrint("RPC failed: " .. tostring(result))
    end
end

function BaseService:Clear()
    self.rpcClient = nil
end

return BaseService
```

## Performance Considerations

- Avoid repeated `LoadObject`/`LoadClass` calls in tight loops — cache the result.
- For hot-path interop, prefer explicit out-parameter objects over implicit allocations.
- Use `UE.UKismetSystemLibrary.IsValid(obj)` to guard against stale references.