# visual_script_client.cgf_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.cgf_blocks
- **Objects:** 70
- **Updated:** 2026-12-02 11:23:36

## Objects

### visual_script_client.cgf_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/cgf_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "Block", 
    "CGF", 
    "CGFClientMeta", 
    "CGFMeta", 
    "GameObjectWrapper", 
    "GenericComponents", 
    "GetVehicleAppearanceGameObject", 
    "GetVehicleGameObject", 
    "HierarchySingletonMixin", 
    "IS_VS_EDITOR", 
    "LOG_WARNING", 
    "OnVehiclePassengerInfo", 
    "RAC", 
    "ROCKET_ACCELERATION_STATE", 
    "RocketAcceleratorEvents", 
    "RocketAcceleratorSettings", 
    "SLOT_TYPE", 
    "SimulatedVehicle", 
    "UNKNOWN_VEHICLE_ID", 
    "Vehicle", 
    "VehiclePassengerInfoWatcher", 
    "_extractRACComponent", 
    "_logger", 
    "absolute_import", 
    "cgf_helpers", 
    "dependencyImporter", 
    "errorVScript", 
    "hasVehiclePassengerCtrl", 
    "logging", 
    "tankStructure", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.ASPECT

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### visual_script_client.cgf_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### visual_script_client.cgf_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.cgf_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### visual_script_client.cgf_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.cgf_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### visual_script_client.cgf_blocks.CGFClientMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "blockAspects"
  ], 
  "bases": [
    "visual_script.cgf_blocks.CGFMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.CGFClientMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.CGFClientMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.CGFMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.CGFMeta.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.CGFMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.CGFMeta.blockCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.CGFMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.CGFMeta.blockColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.CGFMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.CGFMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.CGFMeta"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.GameObjectWrapper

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta", 
    "visual_script_client.cgf_blocks.HierarchySingletonMixin"
  ]
}

**Additional Topics:** Vehicles, Vehicle Customization, Equipment and Consumables

### visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject"
}

**Additional Topics:** Vehicles, Vehicle Customization, Equipment and Consumables

### visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject"
}

**Additional Topics:** Vehicles, Vehicle Customization, Equipment and Consumables, Security and Validation

### visual_script_client.cgf_blocks.GetVehicleGameObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_exec", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta", 
    "visual_script_client.cgf_blocks.HierarchySingletonMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.GetVehicleGameObject._exec

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.GetVehicleGameObject"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.GetVehicleGameObject.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.GetVehicleGameObject"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### visual_script_client.cgf_blocks.HierarchySingletonMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_setHierarchySingleton"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.HierarchySingletonMixin._setHierarchySingleton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.HierarchySingletonMixin"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.IS_VS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_OnVehiclePassengerInfo__onVehiclePassengerUpdate", 
    "_OnVehiclePassengerInfo__onVehiclePassengerUpdating", 
    "_OnVehiclePassengerInfo__subscribe", 
    "_OnVehiclePassengerInfo__subscribeVehicle", 
    "_OnVehiclePassengerInfo__unsubscribe", 
    "_OnVehiclePassengerInfo__updateVehicleInfoByPassenger", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__onVehiclePassengerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__onVehiclePassengerUpdating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__subscribeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__updateVehicleInfoByPassenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### visual_script_client.cgf_blocks.OnVehiclePassengerInfo.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.OnVehiclePassengerInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE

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

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### visual_script_client.cgf_blocks.RocketAcceleratorEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_RocketAcceleratorEvents__activate", 
    "_RocketAcceleratorEvents__deactivate", 
    "_RocketAcceleratorEvents__onStateChange", 
    "_RocketAcceleratorEvents__onTryActivate", 
    "_RocketAcceleratorEvents__onWrongState", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onTryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onWrongState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.cgf_blocks.RocketAcceleratorEvents.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### visual_script_client.cgf_blocks.RocketAcceleratorSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RocketAcceleratorSettings__execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.cgf_blocks.CGFClientMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.cgf_blocks.RocketAcceleratorSettings._RocketAcceleratorSettings__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.cgf_blocks.RocketAcceleratorSettings.blockAspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.RocketAcceleratorSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### visual_script_client.cgf_blocks.SLOT_TYPE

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

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.UNKNOWN_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### visual_script_client.cgf_blocks._extractRACComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameObjectLink)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### visual_script_client.cgf_blocks._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### visual_script_client.cgf_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### visual_script_client.cgf_blocks.hasVehiclePassengerCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- visual_script_client.cgf_blocks - **IMPORTS** -> SimulatedVehicle (Runtime module namespace reference)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **INHERITS** -> visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__subscribe (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__onVehiclePassengerUpdate (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__onVehiclePassengerUpdating (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.OnVehiclePassengerInfo.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__unsubscribe (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__updateVehicleInfoByPassenger (Runtime class dictionary)
- visual_script_client.cgf_blocks.OnVehiclePassengerInfo - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.OnVehiclePassengerInfo._OnVehiclePassengerInfo__subscribeVehicle (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFMeta - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.CGFMeta.blockCategory (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.CGFMeta.blockColor (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.CGFMeta.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.CGFMeta - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.CGFMeta.blockIcon (Runtime class dictionary)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject - **INHERITS** -> visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject - **INHERITS** -> visual_script_client.cgf_blocks.HierarchySingletonMixin (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject._exec (Runtime class dictionary)
- visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.GetVehicleAppearanceGameObject.validate (Runtime class dictionary)
- visual_script_client.cgf_blocks - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.cgf_blocks.RocketAcceleratorSettings - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.RocketAcceleratorSettings - **INHERITS** -> visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.RocketAcceleratorSettings - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.RocketAcceleratorSettings.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorSettings - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.RocketAcceleratorSettings._RocketAcceleratorSettings__execute (Runtime class dictionary)
- visual_script_client.cgf_blocks.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.cgf_blocks - **IMPORTS** -> Vehicle (Runtime module namespace reference)
- visual_script_client.cgf_blocks - **IMPORTS** -> vehicle_systems.tankStructure (Runtime module namespace reference)
- visual_script_client.cgf_blocks - **IMPORTS** -> CGF (Runtime module namespace reference)
- visual_script_client.cgf_blocks.HierarchySingletonMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.cgf_blocks.HierarchySingletonMixin - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.HierarchySingletonMixin._setHierarchySingleton (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.cgf_blocks.Block - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.cgf_blocks - **IMPORTS** -> logging (Runtime module namespace reference)
- visual_script_client.cgf_blocks - **IMPORTS** -> cgf_components.rocket_acceleration_component (Runtime module namespace reference)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents - **INHERITS** -> visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__activate (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onWrongState (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onTryActivate (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.RocketAcceleratorEvents.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__onStateChange (Runtime class dictionary)
- visual_script_client.cgf_blocks.RocketAcceleratorEvents - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.RocketAcceleratorEvents._RocketAcceleratorEvents__deactivate (Runtime class dictionary)
- visual_script_client.cgf_blocks - **IMPORTS** -> cgf_common.cgf_helpers (Runtime module namespace reference)
- visual_script_client.cgf_blocks.CGFClientMeta - **INHERITS** -> visual_script.cgf_blocks.CGFMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.CGFClientMeta - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.CGFClientMeta.blockAspects (Runtime class dictionary)
- visual_script_client.cgf_blocks - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script_client.cgf_blocks.GameObjectWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.cgf_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.cgf_blocks - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- visual_script_client.cgf_blocks - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)
- visual_script_client.cgf_blocks - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- visual_script_client.cgf_blocks.GetVehicleGameObject - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleGameObject - **INHERITS** -> visual_script_client.cgf_blocks.CGFClientMeta (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleGameObject - **INHERITS** -> visual_script_client.cgf_blocks.HierarchySingletonMixin (Runtime class __bases__)
- visual_script_client.cgf_blocks.GetVehicleGameObject - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.GetVehicleGameObject._exec (Runtime class dictionary)
- visual_script_client.cgf_blocks.GetVehicleGameObject - **DECLARES_METHOD** -> visual_script_client.cgf_blocks.GetVehicleGameObject.validate (Runtime class dictionary)