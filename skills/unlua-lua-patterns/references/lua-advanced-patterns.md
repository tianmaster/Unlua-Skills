# Lua Advanced Patterns for UnLua

## 1. Metatable: Operator Overloading

```lua
local Vector = {}
Vector.__index = function(t, k)
    return rawget(Vector, k)
end

Vector.__add = function(a, b)
    return Vector.New(a.X + b.X, a.Y + b.Y, a.Z + b.Z)
end

Vector.__sub = function(a, b)
    return Vector.New(a.X - b.X, a.Y - b.Y, a.Z - b.Z)
end

Vector.__mul = function(a, scalar)
    return Vector.New(a.X * scalar, a.Y * scalar, a.Z * scalar)
end

Vector.__div = function(a, d)
    return Vector.New(a.X / d, a.Y / d, a.Z / d)
end

Vector.__tostring = function(self)
    return "[" .. self.X .. "," .. self.Y .. "," .. self.Z .. "]"
end

function Vector.New(x, y, z)
    local t = { X = x or 0, Y = y or 0, Z = z or 0 }
    setmetatable(t, Vector)
    return t
end

return Vector
```

Key rules:
- Use `rawget` inside `__index` to avoid infinite recursion.
- Arithmetic metamethods receive two operands — handle mixed types if needed.

## 2. Weak Tables

### Shared Constants (define once, reuse everywhere)

```lua
local WeakMeta = {
    V  = { __mode = "v" },
    K  = { __mode = "k" },
    KV = { __mode = "kv" },
}
```

### Value-Weak Cache (objects can be GC'd when nothing else references them)

```lua
local objectCache = setmetatable({}, WeakMeta.V)

function GetOrCreateWidget(key, factory)
    local existing = objectCache[key]
    if existing then return existing end
    local widget = factory()
    objectCache[key] = widget
    return widget
end
```

### Key-Weak Metadata (metadata keyed by UObject, cleaned up when object is destroyed)

```lua
local objectMeta = setmetatable({}, WeakMeta.K)

function SetObjectTag(obj, tag)
    objectMeta[obj] = tag
end

function GetObjectTag(obj)
    return objectMeta[obj]
end
```

### Both-Weak Temporary Cache (collision results, hit caches)

```lua
local hitCache = setmetatable({}, WeakMeta.KV)
```

### Read-Only Table

```lua
local EmptyTable = setmetatable({}, {
    __newindex = function() end
})
```

## 3. Coroutines

### Safe Resume Pattern

```lua
local function SafeResume(co, ...)
    if coroutine.status(co) == "dead" then
        return false, "coroutine is dead"
    end
    local ok, err = coroutine.resume(co, ...)
    if not ok then
        UEPrint("Coroutine error: " .. tostring(err))
        UEPrint(debug.traceback(co))
    end
    return ok, err
end
```

### Coroutine Manager Pattern

```lua
local CoroutineMgr = {}
CoroutineMgr.ActiveList = {}

function CoroutineMgr:Start(fn, ...)
    local co = coroutine.create(fn)
    local ok, err = coroutine.resume(co, ...)
    if not ok then
        UEPrint("Coroutine start error: " .. tostring(err))
        return
    end
    if coroutine.status(co) ~= "dead" then
        table.insert(self.ActiveList, co)
    end
end

function CoroutineMgr:Tick()
    local i = 1
    while i <= #self.ActiveList do
        local co = self.ActiveList[i]
        if coroutine.status(co) == "dead" then
            table.remove(self.ActiveList, i)
        else
            local ok, err = coroutine.resume(co)
            if not ok then
                UEPrint("Coroutine tick error: " .. tostring(err))
                table.remove(self.ActiveList, i)
            else
                i = i + 1
            end
        end
    end
end

return CoroutineMgr
```

## 4. Error Handling

### Standard xpcall Pattern

```lua
local function ErrorHandler(err)
    UEPrint("LUA ERROR: " .. tostring(err))
    UEPrint(debug.traceback())
end

local ok, result = xpcall(SomeFunction, ErrorHandler, arg1, arg2)
```

### Protected Require

```lua
local function SafeRequire(path)
    local ok, mod = xpcall(require, debug.traceback, path)
    if not ok then
        UEPrint("require failed [" .. path .. "]: " .. tostring(mod))
        return nil
    end
    return mod
end
```

### Protected Callback Dispatch

```lua
local function SafeDispatch(callback, ...)
    if not callback then return end
    local ok, err = xpcall(callback, debug.traceback, ...)
    if not ok then
        UEPrint("Callback error: " .. tostring(err))
    end
end
```

## 5. Class Inheritance (UnLua.Class)

### Basic Class Declaration

```lua
local MyActor = UnLua.Class()

function MyActor:ReceiveBeginPlay()
    MyActor.Super.ReceiveBeginPlay(self)
    -- initialization logic
end

function MyActor:ReceiveEndPlay()
    -- cleanup logic
    MyActor.Super.ReceiveEndPlay(self)
end

return MyActor
```

### Delegate Lifecycle Pattern

```lua
local MyActor = UnLua.Class()

function MyActor:ReceiveBeginPlay()
    MyActor.Super.ReceiveBeginPlay(self)
    self.TriggerVolume.OnComponentBeginOverlap:Add(self, self.OnOverlapBegin)
    self.TriggerVolume.OnComponentEndOverlap:Add(self, self.OnOverlapEnd)
end

function MyActor:ReceiveEndPlay()
    self.TriggerVolume.OnComponentBeginOverlap:Remove(self, self.OnOverlapBegin)
    self.TriggerVolume.OnComponentEndOverlap:Remove(self, self.OnOverlapEnd)
    MyActor.Super.ReceiveEndPlay(self)
end

function MyActor:OnOverlapBegin(OverlappedComponent, OtherActor, ...)
    -- handle overlap
end

function MyActor:OnOverlapEnd(OverlappedComponent, OtherActor, ...)
    -- handle end overlap
end

return MyActor
```

## 6. Event System Pattern

### Central Event Manager

```lua
local EventManager = {}
EventManager.Listeners = {}  -- eventName -> { {ref, callback}, ... }

function EventManager:Register(eventName, ref, callback)
    self.Listeners[eventName] = self.Listeners[eventName] or {}
    table.insert(self.Listeners[eventName], { ref = ref, callback = callback })
end

function EventManager:Unregister(eventName, ref)
    local listeners = self.Listeners[eventName]
    if not listeners then return end
    for i = #listeners, 1, -1 do
        if listeners[i].ref == ref then
            table.remove(listeners, i)
        end
    end
end

function EventManager:UnregisterAll(ref)
    for eventName, listeners in pairs(self.Listeners) do
        for i = #listeners, 1, -1 do
            if listeners[i].ref == ref then
                table.remove(listeners, i)
            end
        end
    end
end

function EventManager:Dispatch(eventName, ...)
    local listeners = self.Listeners[eventName]
    if not listeners then return end
    for _, entry in ipairs(listeners) do
        local ok, err = xpcall(entry.callback, debug.traceback, entry.ref, ...)
        if not ok then
            UEPrint("Event [" .. eventName .. "] error: " .. tostring(err))
        end
    end
end

return EventManager
```

## 7. Module Loading and Caching

### Protected Module Loader

```lua
local ModuleLoader = {}
ModuleLoader.TrackedModules = {}

function ModuleLoader:Load(path)
    local ok, mod = xpcall(require, debug.traceback, path)
    if ok and mod then
        self.TrackedModules[path] = true
        return mod
    end
    UEPrint("Module load failed: " .. path)
    return nil
end

function ModuleLoader:Reload(path)
    package.loaded[path] = nil
    return self:Load(path)
end

function ModuleLoader:UnloadAll()
    for path, _ in pairs(self.TrackedModules) do
        package.loaded[path] = nil
    end
    self.TrackedModules = {}
end

return ModuleLoader
```

## 8. Indexed Collection (Ordered Map)

```lua
local IndexedMap = {}
IndexedMap.__index = IndexedMap

function IndexedMap.New()
    return setmetatable({
        _keys = {},
        _values = {},
        _count = 0,
    }, IndexedMap)
end

function IndexedMap:Add(key, value)
    if self._values[key] ~= nil then return false end
    self._count = self._count + 1
    self._keys[self._count] = key
    self._values[key] = value
    return true
end

function IndexedMap:Remove(key)
    if self._values[key] == nil then return false end
    self._values[key] = nil
    for i, k in ipairs(self._keys) do
        if k == key then
            table.remove(self._keys, i)
            self._count = self._count - 1
            break
        end
    end
    return true
end

function IndexedMap:Get(key)
    return self._values[key]
end

function IndexedMap:Count()
    return self._count
end

return IndexedMap
```
