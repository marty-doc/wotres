# visual_script_client.vehicle_mechanics_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.vehicle_mechanics_common
- **Objects:** 83
- **Updated:** 2026-12-02 11:23:38

## Objects

### visual_script_client.vehicle_mechanics_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/vehicle_mechanics_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "ContainersListener", 
    "EDITOR_TYPE", 
    "IComponentLifeCycleListenerLogic", 
    "IMechanicStatesListenerLogic", 
    "IS_VS_EDITOR", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "InitParam", 
    "MECHANIC_KEY_BY_NAME", 
    "SLOT_TYPE", 
    "UNKNOWN_VEHICLE_ID", 
    "VehicleMechanicEventsBlock", 
    "VehicleMechanicKey", 
    "VehicleMechanicLifeCycleEventsBlock", 
    "VehicleMechanicStateEventsBlock", 
    "VehicleMechanicsMeta", 
    "VehicleSelectableMechanicEventsBlock", 
    "VehiclesTrackingWatcher", 
    "absolute_import", 
    "buildStrKeysValue", 
    "cgf_helpers", 
    "dependencyImporter", 
    "eventHandler", 
    "mechanic_trackers", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### visual_script_client.vehicle_mechanics_common.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Vehicles

### visual_script_client.vehicle_mechanics_common.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.vehicle_mechanics_common.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.vehicle_mechanics_common.ContainersListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling, Vehicles

### visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.InitParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.UNKNOWN_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_VehicleMechanicEventsBlock__subscribe", 
    "_VehicleMechanicEventsBlock__unsubscribe", 
    "_getVehicleMechanicKey", 
    "blockAspects", 
    "captionText"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicKey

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

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_onComponentAvatarReady", 
    "_onComponentDestroyed", 
    "_onComponentParamsCollected", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentParamsCollected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EVENTS_NAME", 
    "_onStateObservation", 
    "_onStatePrepared", 
    "_onStateTransition", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "blockCategory"
  ], 
  "bases": [
    "visual_script.vehicle_blocks.VehicleMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInitParamMechanics", 
    "_getVehicleMechanicKey", 
    "initParams"
  ], 
  "bases": [
    "visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock._getInitParamMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock._getVehicleMechanicKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, initParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock.initParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclesTrackingCtrl", 
    "startCurrentVehicleMechanicsTracking", 
    "startVehicleMechanicsTracking", 
    "stopCurrentVehicleMechanicsTracking", 
    "stopVehicleMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### visual_script_client.vehicle_mechanics_common.buildStrKeysValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.vehicle_mechanics_common.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

## Relationships

- visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicKey - **DECLARES_PROPERTY** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStateObservation (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock._onStateTransition (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicStateEventsBlock.onStatePrepared (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentReleasing (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onMechanicComponentCatching (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock._onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicLifeCycleEventsBlock.onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block._getInitParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.onStartScript (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.blockId (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.validate (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block._writeLog (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.planName (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block._getSlots (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.Block - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.Block.captionText (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta - **INHERITS** -> visual_script.vehicle_blocks.VehicleMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.InitParam - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common - **IMPORTS** -> cgf_common.cgf_helpers (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock - **INHERITS** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock._getInitParamMechanics (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleSelectableMechanicEventsBlock.initParams (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.ContainersListener - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.ContainersListener.subscribeTo (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.ContainersListener - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **INHERITS** -> visual_script.vehicle_mechanics_blocks.VehicleMechanicsMeta (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._getVehicleMechanicKey (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock.blockAspects (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__unsubscribe (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock.captionText (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock - **DECLARES_METHOD** -> visual_script_client.vehicle_mechanics_common.VehicleMechanicEventsBlock._VehicleMechanicEventsBlock__subscribe (Runtime class dictionary)
- visual_script_client.vehicle_mechanics_common - **IMPORTS** -> vehicles.mechanics.mechanic_trackers (Runtime module namespace reference)