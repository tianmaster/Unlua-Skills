# Binding Checklist

Before changing code, verify all of the following:

1. The target object uses the intended binding mode: static or dynamic.
2. The Lua module path is relative to `Content/Script`, dot-separated, no extension.
3. The Lua file exists at the matching path.
4. The Lua file ends with `return UnLua.Class()`.
5. The target lifecycle function exists and is spelled correctly.
6. Super calls are present where needed: `ClassName.Super.FunctionName(self, ...)`.
7. Delegate `Add` calls in `ReceiveBeginPlay` have matching `Remove` calls in `ReceiveEndPlay`.
8. The problem can be reproduced with a tutorial-equivalent minimal case.

## Lifecycle Methods Reference

### UE-Bound Objects (Actor, Pawn, Character, Widget, Component)

| Method | When | Notes |
|--------|------|-------|
| `Initialize` | After Lua binding completes | First Lua entry point |
| `ReceiveBeginPlay` | Actor added to world | Pair with `ReceiveEndPlay` |
| `ReceiveEndPlay` | Actor removed from world | Clean up delegates and events |
| `Construct` | UserWidget created | For UMG widgets |
| `Destruct` | UserWidget destroyed | Release UI references |
| `ReceiveTick` | Every frame (if enabled) | Performance-sensitive |

### Lua-Managed Objects (pure Lua services, managers)

| Method | When | Notes |
|--------|------|-------|
| `Init` | Explicit initialization | Set up internal state |
| `Clear` | Explicit teardown | Nil-out references, unregister events |
| `OnInit` | Hook called from `Init` | Override in subclass |
| `OnClear` | Hook called from `Clear` | Override in subclass |

### Super Call Pattern

```lua
function MyActor:ReceiveBeginPlay()
    MyActor.Super.ReceiveBeginPlay(self)
    -- your logic here
end
```

## Fast References

- `Content/Script/Tutorials/01_HelloWorld.lua`
- `Content/Script/Tutorials/02_OverrideBlueprintEvents.lua`
- `Docs/CN/UnLua_Programming_Guide.md`