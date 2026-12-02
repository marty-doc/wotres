# vehicles.components.vehicle_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicles.components.vehicle_component
- **Objects:** 61
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.components.vehicle_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/components/vehicle_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AppearanceState", 
    "BigWorld", 
    "ContainersListener", 
    "EventsQuery", 
    "ILifeCycleComponent", 
    "IVehicleEventsListenerLogic", 
    "ReplicableDynamicScriptComponent", 
    "VehicleDynamicComponent", 
    "_logger", 
    "absolute_import", 
    "createComponentLifeCycleEvents", 
    "eventHandler", 
    "g_playerEvents", 
    "ifAppearanceReady", 
    "ifPlayerVehicle", 
    "logging", 
    "skipInEditor", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.AppearanceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVATED", 
    "COMPONENTS_CREATED", 
    "CONSTRUCTED", 
    "CREATED", 
    "DEACTIVATED", 
    "DESTROYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.AppearanceState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.AppearanceState"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Localization and Text

### vehicles.components.vehicle_component.ContainersListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_component.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.EventsQuery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EVENTS_PROPERTY_NAME", 
    "_getEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_component.EventsQuery._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, object)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.EventsQuery"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_component.ILifeCycleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getComponentParams", 
    "lifeCycleEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.ILifeCycleComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.ILifeCycleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.ILifeCycleComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.vehicle_component.ILifeCycleComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onCurrentShellChanged", 
    "onDiscreteShotDone", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onObserverVehicleDataUpdated", 
    "onShowDamageFromShot", 
    "onSiegeStateUpdated", 
    "onVehicleDestroyed", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicle Customization, Equipment and Consumables, User Interface

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicle Customization, Equipment and Consumables, User Interface

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Ballistics and Shells, Equipment and Consumables, User Interface

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onDiscreteShotDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Damage and Destruction, Equipment and Consumables, User Interface

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onShowDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, damageFactor, lastMaterialIsShield)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Damage and Destruction, Equipment and Consumables, User Interface

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onVehicleDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Damage and Destruction, Equipment and Consumables, User Interface

### vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onVehicleHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, newHealth, oldHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.IVehicleEventsListenerLogic"
}

**Additional Topics:** Events and Handlers, Damage and Destruction, Equipment and Consumables, User Interface

### vehicles.components.vehicle_component.ReplicableDynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicles.components.vehicle_component.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.components.vehicle_component.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### vehicles.components.vehicle_component.createComponentLifeCycleEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_component.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### vehicles.components.vehicle_component.ifAppearanceReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.ifPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### vehicles.components.vehicle_component.skipInEditor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- vehicles.components.vehicle_component - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicles.components.vehicle_component.EventsQuery - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.components.vehicle_component.EventsQuery - **DECLARES_METHOD** -> vehicles.components.vehicle_component.EventsQuery._getEvents (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onCollectAmmoStates (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onVehicleHealthChanged (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onCollectShotParams (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onAppearanceReset (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onCurrentShellChanged (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onDynamicComponentDestroyed (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onVehicleDestroyed (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onShowDamageFromShot (Runtime class dictionary)
- vehicles.components.vehicle_component.IVehicleEventsListenerLogic - **DECLARES_METHOD** -> vehicles.components.vehicle_component.IVehicleEventsListenerLogic.onDiscreteShotDone (Runtime class dictionary)
- vehicles.components.vehicle_component.AppearanceState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicles.components.vehicle_component.AppearanceState - **DECLARES_METHOD** -> vehicles.components.vehicle_component.AppearanceState._member_type_ (Runtime class dictionary)
- vehicles.components.vehicle_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.components.vehicle_component - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_PROPERTY** -> vehicles.components.vehicle_component.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- vehicles.components.vehicle_component.VehicleDynamicComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- vehicles.components.vehicle_component.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- vehicles.components.vehicle_component.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.components.vehicle_component.ContainersListener - **DECLARES_METHOD** -> vehicles.components.vehicle_component.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.components.vehicle_component.ContainersListener - **DECLARES_METHOD** -> vehicles.components.vehicle_component.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.components.vehicle_component - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.components.vehicle_component.ReplicableDynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- vehicles.components.vehicle_component.ILifeCycleComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.components.vehicle_component.ILifeCycleComponent - **DECLARES_PROPERTY** -> vehicles.components.vehicle_component.ILifeCycleComponent.lifeCycleEvents (Runtime property descriptor)
- vehicles.components.vehicle_component.ILifeCycleComponent - **DECLARES_METHOD** -> vehicles.components.vehicle_component.ILifeCycleComponent.getComponentParams (Runtime class dictionary)
- vehicles.components.vehicle_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)