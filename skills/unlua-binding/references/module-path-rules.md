# Module Path Rules

## Canonical Rule

The Lua module path is relative to `Content/Script` and uses `.` as the separator.
No file extension. No leading or trailing dots.

Examples:

- `Content/Script/GameModes/BP_MyGameMode.lua` -> `GameModes.BP_MyGameMode`
- runtime actor binding -> `Weapon.BP_DefaultProjectile_C`
- runtime object binding -> `Objects.ProxyObject`
- component binding -> `Feature.MAYDAY.Script.Modplay.Core.Vehicle.MAYVehicleComponent`

## Static Binding

- C++ classes implement `IUnLuaInterface` and return the module path from `GetModuleName_Implementation()`.
- Blueprints implement `UnLuaInterface` and return the module path from `GetModuleName()`.

C++ example:

```cpp
class UMyComponent : public UActorComponent, public IUnLuaInterface
{
    GENERATED_BODY()
    virtual FString GetModuleName_Implementation() const override
    {
        return TEXT("MyFeature.Components.MyComponent");
    }
};
```

## Dynamic Binding

- Spawned actors: pass the module path as the last argument to `SpawnActor`.

```lua
local Actor = World:SpawnActor(ActorClass, Transform, ESpawnActorCollisionHandlingMethod.AlwaysSpawn, self, self, "MyFeature.Actors.MyActor")
```

- Runtime-created objects: pass the module path during `NewObject`.

## Component Binding

- Components that implement `IUnLuaInterface` are bound independently from their owning actor.
- The component's `GetModuleName` controls its own Lua module, separate from the actor's.

## Common Mismatches

- using slash-separated paths (`GameModes/BP_MyGameMode` instead of `GameModes.BP_MyGameMode`)
- returning a path relative to `Content` instead of `Content/Script`
- file name and returned module path differ in case or suffix
- including `.lua` extension in the module path
- empty or nil return from `GetModuleName` (silently skips binding)