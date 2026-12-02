# PillboxSiegeComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/PillboxSiegeComponent
- **Objects:** 86
- **Updated:** 2026-12-02 10:57:01

## Objects

### PillboxSiegeComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PillboxSiegeComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicCommandsEvents", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "Input", 
    "PillboxSiegeComponent", 
    "PillboxSiegeModeState", 
    "PlayerVehicleInputPredicate", 
    "ReprInjector", 
    "TriggerEvent", 
    "VEHICLE_SIEGE_STATE", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_logger", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "ifObservedVehicle", 
    "ifPlayerVehicle", 
    "logging", 
    "namedtuple", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.IMechanicCommandsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.IMechanicCommandsEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.IMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.IMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.IMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.IMechanicStatesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.IMechanicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "DURATION", 
    "HOLD_ACTION_NAME", 
    "HOLD_TIME", 
    "PBS_PROFILE_NAME", 
    "TAP_ACTION_NAME", 
    "TAP_TIME", 
    "_PillboxSiegeComponent__attachInput", 
    "_PillboxSiegeComponent__detachInput", 
    "_PillboxSiegeComponent__notifyStateChange", 
    "_PillboxSiegeComponent__onHoldCanceled", 
    "_PillboxSiegeComponent__onHoldCompleted", 
    "_PillboxSiegeComponent__onHoldStarted", 
    "_PillboxSiegeComponent__onTapCanceled", 
    "_PillboxSiegeComponent__onTapCompleted", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
    "onDestroy", 
    "set_publicStatus", 
    "set_status", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__attachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__detachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__notifyStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onTapCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onTapCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent.set_publicStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.PillboxSiegeComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.PillboxSiegeModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isStateSwitching", 
    "isTransition", 
    "progress", 
    "timeLeft", 
    "toSiegeState"
  ], 
  "bases": [
    "PillboxSiegeComponent.PillboxSiegeModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeModeState.isStateSwitching

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeModeState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeModeState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeModeState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PillboxSiegeModeState.toSiegeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.PillboxSiegeModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PillboxSiegeComponent.PlayerVehicleInputPredicate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Vehicles

### PillboxSiegeComponent.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.TriggerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### PillboxSiegeComponent.TriggerEvent.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.TriggerEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent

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

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### PillboxSiegeComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleMechanicCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "PillboxSiegeComponent.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PillboxSiegeComponent.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### PillboxSiegeComponent.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### PillboxSiegeComponent.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### PillboxSiegeComponent.ifObservedVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.ifPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PillboxSiegeComponent.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- PillboxSiegeComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.PlayerVehicleInputPredicate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.ReprInjector - **DECLARES_METHOD** -> PillboxSiegeComponent.ReprInjector.simple (Runtime class dictionary)
- PillboxSiegeComponent.ReprInjector - **DECLARES_METHOD** -> PillboxSiegeComponent.ReprInjector.withParent (Runtime class dictionary)
- PillboxSiegeComponent.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- PillboxSiegeComponent.VehicleMechanicCommand - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- PillboxSiegeComponent.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicState - **DECLARES_METHOD** -> PillboxSiegeComponent.IMechanicState.isTransition (Runtime class dictionary)
- PillboxSiegeComponent.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> PillboxSiegeComponent.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- PillboxSiegeComponent.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> PillboxSiegeComponent.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- PillboxSiegeComponent.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> PillboxSiegeComponent.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- PillboxSiegeComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- PillboxSiegeComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> PillboxSiegeComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- PillboxSiegeComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- PillboxSiegeComponent.PillboxSiegeComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeComponent - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_PROPERTY** -> PillboxSiegeComponent.PillboxSiegeComponent.statesEvents (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__attachInput (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onTapCompleted (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldCompleted (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldStarted (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_PROPERTY** -> PillboxSiegeComponent.PillboxSiegeComponent.commandsEvents (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onTapCanceled (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__onHoldCanceled (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._onAvatarReady (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__detachInput (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._onAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent.getMechanicState (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent.onDestroy (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent.set_publicStatus (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent.set_status (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeComponent._PillboxSiegeComponent__notifyStateChange (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeComponent - **DECLARES_PROPERTY** -> PillboxSiegeComponent.PillboxSiegeComponent.vehicleMechanicKey (Runtime property descriptor)
- PillboxSiegeComponent.IMechanicCommandsEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicCommandsEvents - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- PillboxSiegeComponent.TriggerEvent - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- PillboxSiegeComponent.TriggerEvent - **DECLARES_PROPERTY** -> PillboxSiegeComponent.TriggerEvent.name (Runtime property descriptor)
- PillboxSiegeComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> PillboxSiegeComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- PillboxSiegeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- PillboxSiegeComponent.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> PillboxSiegeComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- PillboxSiegeComponent - **IMPORTS** -> weakref (Runtime module namespace reference)
- PillboxSiegeComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- PillboxSiegeComponent.PillboxSiegeModeState - **INHERITS** -> PillboxSiegeComponent.PillboxSiegeModeState (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeModeState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- PillboxSiegeComponent.PillboxSiegeModeState - **DECLARES_PROPERTY** -> PillboxSiegeComponent.PillboxSiegeModeState.timeLeft (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeModeState - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeModeState.isTransition (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeModeState - **DECLARES_PROPERTY** -> PillboxSiegeComponent.PillboxSiegeModeState.progress (Runtime property descriptor)
- PillboxSiegeComponent.PillboxSiegeModeState - **DECLARES_METHOD** -> PillboxSiegeComponent.PillboxSiegeModeState.toSiegeState (Runtime class dictionary)
- PillboxSiegeComponent.PillboxSiegeModeState - **DECLARES_PROPERTY** -> PillboxSiegeComponent.PillboxSiegeModeState.isStateSwitching (Runtime property descriptor)
- PillboxSiegeComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> PillboxSiegeComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- PillboxSiegeComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> PillboxSiegeComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- PillboxSiegeComponent - **IMPORTS** -> Input (Runtime module namespace reference)
- PillboxSiegeComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- PillboxSiegeComponent.IMechanicStatesEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- PillboxSiegeComponent.IMechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)