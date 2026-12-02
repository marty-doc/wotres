# SpecBoostModeComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/SpecBoostModeComponent
- **Objects:** 83
- **Updated:** 2026-12-02 10:57:05

## Objects

### SpecBoostModeComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SpecBoostModeComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "DEFAULT_SPEC_BOOST_MODE_PARAMS", 
    "DEFAULT_SPEC_BOOST_MODE_STATE", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicStatesComponent", 
    "ISpecBoostModeMechanicParams", 
    "ISpecBoostModeMechanicState", 
    "PHASED_MECHANIC_STATE", 
    "ReprInjector", 
    "SpecBoostModeComponent", 
    "SpecBoostModeMechanicParams", 
    "SpecBoostModeMechanicState", 
    "SpecBoostModeMechanicVariant", 
    "VehicleDynamicComponent", 
    "VehicleMechanic", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.DEFAULT_SPEC_BOOST_MODE_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_mechanicVariant", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.DEFAULT_SPEC_BOOST_MODE_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SpecBoostModeMechanicState__baseTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SpecBoostModeMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SpecBoostModeMechanicState__endTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.IMechanicCommandsComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.IMechanicCommandsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SpecBoostModeComponent.IMechanicComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.IMechanicStatesComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SpecBoostModeComponent.ISpecBoostModeMechanicParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ISpecBoostModeMechanicParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.ISpecBoostModeMechanicParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ISpecBoostModeMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "progress", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ISpecBoostModeMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.ISpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ISpecBoostModeMechanicState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.ISpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ISpecBoostModeMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.ISpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ISpecBoostModeMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.ISpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.PHASED_MECHANIC_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.PHASED_MECHANIC_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.PHASED_MECHANIC_STATE"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ReprInjector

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.ReprInjector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.ReprInjector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_SpecBoostModeComponent__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_status", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent._SpecBoostModeComponent__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.SpecBoostModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.SpecBoostModeMechanicParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams", 
    "vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeMechanicParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.SpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.SpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.SpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicVariant

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMBAT_THROTTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicVariant", 
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.SpecBoostModeMechanicVariant._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.SpecBoostModeMechanicVariant"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleMechanic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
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
    "SPEC_BOOST_MODE", 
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
    "WHEELED_DASH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "find"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleMechanic._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleMechanic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleMechanic.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleMechanic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleMechanicCommand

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "SpecBoostModeComponent.VehicleMechanicCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleMechanicKey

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpecBoostModeComponent.VehicleMechanicKey"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### SpecBoostModeComponent.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SpecBoostModeComponent.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SpecBoostModeComponent.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### SpecBoostModeComponent.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- SpecBoostModeComponent - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState (Instance found in module global namespace)
- SpecBoostModeComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- SpecBoostModeComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> SpecBoostModeComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- SpecBoostModeComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SpecBoostModeComponent.ReprInjector - **DECLARES_METHOD** -> SpecBoostModeComponent.ReprInjector.simple (Runtime class dictionary)
- SpecBoostModeComponent.ReprInjector - **DECLARES_METHOD** -> SpecBoostModeComponent.ReprInjector.withParent (Runtime class dictionary)
- SpecBoostModeComponent.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- SpecBoostModeComponent.VehicleMechanicCommand - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeMechanicParams - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- SpecBoostModeComponent.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SpecBoostModeComponent.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> SpecBoostModeComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- SpecBoostModeComponent.SpecBoostModeMechanicState - **INHERITS** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeMechanicState - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> SpecBoostModeComponent.SpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- SpecBoostModeComponent.SpecBoostModeMechanicState - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeMechanicState.isTransition (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> SpecBoostModeComponent.SpecBoostModeMechanicState.progress (Runtime property descriptor)
- SpecBoostModeComponent.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> SpecBoostModeComponent.SpecBoostModeMechanicState.state (Runtime property descriptor)
- SpecBoostModeComponent.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- SpecBoostModeComponent.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- SpecBoostModeComponent.VehicleMechanic - **INHERITS** -> enum.Enum (Runtime class __bases__)
- SpecBoostModeComponent.VehicleMechanic - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleMechanic.find (Runtime class dictionary)
- SpecBoostModeComponent.VehicleMechanic - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleMechanic._member_type_ (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SpecBoostModeComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- SpecBoostModeComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- SpecBoostModeComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- SpecBoostModeComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> SpecBoostModeComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- SpecBoostModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- SpecBoostModeComponent.ISpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- SpecBoostModeComponent.ISpecBoostModeMechanicParams - **DECLARES_METHOD** -> SpecBoostModeComponent.ISpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeComponent - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_PROPERTY** -> SpecBoostModeComponent.SpecBoostModeComponent.statesEvents (Runtime property descriptor)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent.tryActivate (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent._onAppearanceReady (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent._SpecBoostModeComponent__updateMechanicState (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent.getMechanicState (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent._collectComponentParams (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent.onDestroy (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent.set_status (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_PROPERTY** -> SpecBoostModeComponent.SpecBoostModeComponent.commandsEvents (Runtime property descriptor)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_PROPERTY** -> SpecBoostModeComponent.SpecBoostModeComponent.vehicleMechanicKey (Runtime property descriptor)
- SpecBoostModeComponent.SpecBoostModeComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeComponent.getComponentParams (Runtime class dictionary)
- SpecBoostModeComponent.PHASED_MECHANIC_STATE - **DECLARES_METHOD** -> SpecBoostModeComponent.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- SpecBoostModeComponent - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams (Instance found in module global namespace)
- SpecBoostModeComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- SpecBoostModeComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SpecBoostModeComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> SpecBoostModeComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- SpecBoostModeComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> SpecBoostModeComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- SpecBoostModeComponent.SpecBoostModeMechanicVariant - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicVariant (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeMechanicVariant - **INHERITS** -> enum.Enum (Runtime class __bases__)
- SpecBoostModeComponent.SpecBoostModeMechanicVariant - **DECLARES_METHOD** -> SpecBoostModeComponent.SpecBoostModeMechanicVariant._member_type_ (Runtime class dictionary)
- SpecBoostModeComponent.ISpecBoostModeMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- SpecBoostModeComponent.ISpecBoostModeMechanicState - **DECLARES_METHOD** -> SpecBoostModeComponent.ISpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- SpecBoostModeComponent.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> SpecBoostModeComponent.ISpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- SpecBoostModeComponent.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> SpecBoostModeComponent.ISpecBoostModeMechanicState.progress (Runtime property descriptor)
- SpecBoostModeComponent.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> SpecBoostModeComponent.ISpecBoostModeMechanicState.state (Runtime property descriptor)