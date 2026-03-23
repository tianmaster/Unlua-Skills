# Debug Sources

## Docs

- `Docs/CN/Debugging.md`
- `Docs/CN/FAQ.md`
- `Docs/CN/API.md`

## Runtime Script Patterns

- `Plugins/UnLua/Content/Script/UnLuaAsyncEventManager.lua`
  - weak tables for ownership-sensitive callback storage
  - `xpcall(..., debug.traceback, ...)` for guarded callback execution
  - `funcCache` updates for hot reload callback replacement

## Behavior Specs

- `Plugins/UnLuaTestSuite/Source/UnLuaTestSuite/Private/Specs/LuaDeadLoopCheck.spec.cpp`
- `Plugins/UnLuaTestSuite/Source/UnLuaTestSuite/Private/Specs/LuaLib_Delegate.spec.cpp`
- `Plugins/UnLuaTestSuite/Source/UnLuaTestSuite/Private/Specs/LuaLib_MulticastDelegate.spec.cpp`
- `Plugins/UnLuaTestSuite/Source/UnLuaTestSuite/Private/Specs/LuaLib_Array.spec.cpp`
- `Plugins/UnLuaTestSuite/Source/UnLuaTestSuite/Private/Specs/LuaLib_Map.spec.cpp`

## Weak Table Debugging

When debugging GC-related issues:

1. Check which `__mode` is used on the table (`"v"`, `"k"`, or `"kv"`).
2. Verify whether the stored object has at least one strong reference elsewhere.
3. Use `collectgarbage("count")` to check memory pressure.
4. Insert temporary strong references to confirm whether GC is the root cause.

Common weak table patterns:

```lua
-- Value-weak: values can be GC'd when no other refs exist
local cache = setmetatable({}, { __mode = "v" })

-- Key-weak: keys can be GC'd (useful for object-keyed metadata)
local metadata = setmetatable({}, { __mode = "k" })

-- Both-weak: both keys and values can be GC'd
local tempCache = setmetatable({}, { __mode = "kv" })
```

## Coroutine State Debugging

When debugging async/coroutine issues:

1. Check coroutine status with `coroutine.status(co)` — `"suspended"`, `"running"`, `"dead"`, `"normal"`.
2. A `"dead"` coroutine that completed with an error means the error was not caught.
3. Always wrap `coroutine.resume` to capture errors:

```lua
local ok, err = coroutine.resume(co, ...)
if not ok then
    print("Coroutine error: " .. tostring(err))
    print(debug.traceback(co))
end
```

## Event System Cleanup Verification

When debugging leaked callbacks across levels:

1. Check that `UnRegisterEventsOfRef(self)` is called in `ReceiveEndPlay`.
2. Verify the event manager's internal `Ref2Func` map is cleaned after EndPlay.
3. Add logging at unregister points to confirm cleanup order.