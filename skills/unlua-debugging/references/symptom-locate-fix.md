# Symptom -> Locate -> Fix

## Module Path Does Not Resolve

- Locate: compare `GetModuleName` against the file path under `Content/Script`.
- Fix: return the dot-separated path relative to `Content/Script`. No slashes, no `.lua` extension.

## Binding Exists But No Lua Lifecycle Runs

- Locate: confirm whether the object is statically or dynamically bound and whether the Lua file returns `UnLua.Class()`.
- Fix: align the binding mode and copy the nearest tutorial-backed baseline.

## C++ Calls Lua But Nothing Happens

- Locate: verify Build.cs dependencies and confirm the target Lua function is available in the loaded table or module.
- Fix: start from the `08_CppCallLua` tutorial path and remove custom layers until the baseline works.

## Debugger Cannot Connect

- Locate: verify `LuaPanda.lua` placement, socket dependency, host, and port.
- Fix: use the documented setup in `Docs/CN/Debugging.md` and confirm `Plugins/UnLuaExtensions` is present.

## Callback Breaks After Hot Reload

- Locate: inspect callback replacement and cache synchronization logic.
- Fix: follow the `funcCache` replacement model used by the async event manager.

## Delegate Add/Remove Mismatch

- Symptom: callback fires initially but leaks or crashes after the bound object is re-created.
- Locate: `OnComponentBeginOverlap:Add(self, self.OnOverlap)` in `ReceiveBeginPlay` has no matching `Remove` in `ReceiveEndPlay`.
- Fix: always pair delegate registration symmetrically:

```lua
function MyActor:ReceiveBeginPlay()
    self.Trigger.OnComponentBeginOverlap:Add(self, self.OnOverlap)
end

function MyActor:ReceiveEndPlay()
    self.Trigger.OnComponentBeginOverlap:Remove(self, self.OnOverlap)
end
```

## Weak-Table Referenced Object Crashes Callback

- Symptom: callback fires but the target object has been garbage collected, causing a nil access.
- Locate: the object was stored only in a weak table (`__mode = "v"` or `"kv"`) with no strong reference.
- Fix: hold a strong reference for the duration the callback must be valid, or move the callback binding to non-weak storage.

## Coroutine Error Silently Swallowed

- Symptom: a coroutine-based async flow stops partway through without any error log.
- Locate: `coroutine.resume(co)` was called without checking its return value.
- Fix: always check and log:

```lua
local ok, err = coroutine.resume(co, ...)
if not ok then
    UEPrint("Coroutine error: " .. tostring(err))
    UEPrint(debug.traceback(co))
end
```

## Require Returns Nil Silently

- Symptom: `require("Some.Module.Path")` returns nil and no error is raised.
- Locate: the module path has a typo, wrong case, or uses slashes instead of dots.
- Fix: wrap require with xpcall to surface the underlying error:

```lua
local ok, mod = xpcall(require, debug.traceback, "Some.Module.Path")
if not ok then UEPrint("require failed: " .. tostring(mod)) end
```

## Event Callbacks Leak Across Level Transitions

- Symptom: callbacks from a previous level fire in a new level, causing unexpected behavior.
- Locate: `RegisterEvent` was called but `UnRegisterEvent` was not called in `ReceiveEndPlay`.
- Fix: always unregister all events for `self` in teardown:

```lua
function MyActor:ReceiveEndPlay()
    EventManager:UnRegisterEventsOfRef(self)
end
```

## Hot Reload Leaves Stale Module Cache

- Symptom: code changes to a Lua file are not picked up after hot reload.
- Locate: old module table is still in `package.loaded`.
- Fix: clear the cache entry before re-requiring:

```lua
package.loaded["MyModule.Path"] = nil
local fresh = require("MyModule.Path")
```

Or rely on the engine's built-in hot-reload mechanism which handles this automatically.