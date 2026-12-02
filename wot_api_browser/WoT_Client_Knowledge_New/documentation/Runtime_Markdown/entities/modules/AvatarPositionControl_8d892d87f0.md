# AvatarPositionControl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarPositionControl
- **Objects:** 36
- **Updated:** 2026-12-02 10:56:43

## Objects

### AvatarPositionControl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarPositionControl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AvatarPositionControl", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "ConsistentMatrices", 
    "Event", 
    "Math", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "logging", 
    "math_utils", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FOLLOW_CAMERA_MAX_DEVIATION", 
    "_AvatarPositionControl__doBind", 
    "_AvatarPositionControl__doUnbind", 
    "_AvatarPositionControl__followCameraTick", 
    "_AvatarPositionControl__resetSwitching", 
    "bindToVehicle", 
    "destroy", 
    "followCamera", 
    "getFollowCamera", 
    "isSwitching", 
    "moveTo", 
    "onAvatarVehicleChanged", 
    "switchViewpoint"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__doBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__doUnbind

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__followCameraTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Timers and Scheduling

### AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__resetSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl.bindToVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarPositionControl.AvatarPositionControl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl.followCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl.getFollowCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl.isSwitching

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl.moveTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.AvatarPositionControl.onAvatarVehicleChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarPositionControl.AvatarPositionControl.switchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isViewpoint, vehOrPointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.AvatarPositionControl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarPositionControl.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### AvatarPositionControl.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### AvatarPositionControl.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### AvatarPositionControl.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### AvatarPositionControl.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarPositionControl.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### AvatarPositionControl.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### AvatarPositionControl.ConsistentMatrices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ConsistentMatrices__linkOwnVehicle", 
    "_ConsistentMatrices__setTarget", 
    "attachedVehicleMatrix", 
    "notifyEnterWorld", 
    "notifyLeaveWorld", 
    "notifyPreBind", 
    "notifyVehicleChanged", 
    "notifyVehicleLoaded", 
    "notifyViewPointChanged", 
    "ownVehicleMatrix", 
    "ownVehicleTurretMProv"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.ConsistentMatrices._ConsistentMatrices__linkOwnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarPositionControl.ConsistentMatrices._ConsistentMatrices__setTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables

### AvatarPositionControl.ConsistentMatrices.attachedVehicleMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarPositionControl.ConsistentMatrices.notifyEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AvatarPositionControl.ConsistentMatrices.notifyLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AvatarPositionControl.ConsistentMatrices.notifyPreBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AvatarPositionControl.ConsistentMatrices.notifyVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### AvatarPositionControl.ConsistentMatrices.notifyVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatar, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### AvatarPositionControl.ConsistentMatrices.notifyViewPointChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### AvatarPositionControl.ConsistentMatrices.ownVehicleMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AvatarPositionControl.ConsistentMatrices.ownVehicleTurretMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarPositionControl.ConsistentMatrices"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

### AvatarPositionControl.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AvatarPositionControl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarPositionControl.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AvatarPositionControl._logger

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

## Relationships

- AvatarPositionControl.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarPositionControl.CallbackDelayer - **DECLARES_METHOD** -> AvatarPositionControl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer - **DECLARES_METHOD** -> AvatarPositionControl.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer - **DECLARES_METHOD** -> AvatarPositionControl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer - **DECLARES_METHOD** -> AvatarPositionControl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer - **DECLARES_METHOD** -> AvatarPositionControl.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarPositionControl.CallbackDelayer - **DECLARES_METHOD** -> AvatarPositionControl.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarPositionControl - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarPositionControl.ConsistentMatrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_PROPERTY** -> AvatarPositionControl.ConsistentMatrices.ownVehicleMatrix (Runtime property descriptor)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_METHOD** -> AvatarPositionControl.ConsistentMatrices.notifyEnterWorld (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_PROPERTY** -> AvatarPositionControl.ConsistentMatrices.attachedVehicleMatrix (Runtime property descriptor)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_METHOD** -> AvatarPositionControl.ConsistentMatrices.notifyVehicleLoaded (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_METHOD** -> AvatarPositionControl.ConsistentMatrices.notifyPreBind (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_METHOD** -> AvatarPositionControl.ConsistentMatrices.notifyVehicleChanged (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_METHOD** -> AvatarPositionControl.ConsistentMatrices._ConsistentMatrices__linkOwnVehicle (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_METHOD** -> AvatarPositionControl.ConsistentMatrices.notifyLeaveWorld (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_METHOD** -> AvatarPositionControl.ConsistentMatrices._ConsistentMatrices__setTarget (Runtime class dictionary)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_PROPERTY** -> AvatarPositionControl.ConsistentMatrices.ownVehicleTurretMProv (Runtime property descriptor)
- AvatarPositionControl.ConsistentMatrices - **DECLARES_METHOD** -> AvatarPositionControl.ConsistentMatrices.notifyViewPointChanged (Runtime class dictionary)
- AvatarPositionControl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarPositionControl - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarPositionControl - **IMPORTS** -> weakref (Runtime module namespace reference)
- AvatarPositionControl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarPositionControl.AvatarPositionControl - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_PROPERTY** -> AvatarPositionControl.AvatarPositionControl.onAvatarVehicleChanged (Runtime property descriptor)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__followCameraTick (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl.bindToVehicle (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl.getFollowCamera (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_PROPERTY** -> AvatarPositionControl.AvatarPositionControl.isSwitching (Runtime property descriptor)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__doBind (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl.followCamera (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__resetSwitching (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl._AvatarPositionControl__doUnbind (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl.switchViewpoint (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl.destroy (Runtime class dictionary)
- AvatarPositionControl.AvatarPositionControl - **DECLARES_METHOD** -> AvatarPositionControl.AvatarPositionControl.moveTo (Runtime class dictionary)
- AvatarPositionControl - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarPositionControl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarPositionControl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- AvatarPositionControl.Event - **DECLARES_METHOD** -> AvatarPositionControl.Event.clear (Runtime class dictionary)
- AvatarPositionControl - **IMPORTS** -> constants (Runtime module namespace reference)