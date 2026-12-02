# GrinchTargetLockingComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchTargetLockingComponent
- **Objects:** 27
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchTargetLockingComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchTargetLockingComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "DynamicScriptComponent", 
    "Event", 
    "GrinchTargetLockingComponent", 
    "NULL_ENTITY_ID", 
    "Union", 
    "VEHICLE_MARKER_UPDATE_TIME", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTargetLockingComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchTargetLockingComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### GrinchTargetLockingComponent.GrinchTargetLockingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CHECK_STATUS_TICK", 
    "_GrinchTargetLockingComponent__initDelayer", 
    "_GrinchTargetLockingComponent__isVehicleVisible", 
    "_checkDelayStatus", 
    "_enableCanShoot", 
    "_onAvatarReady", 
    "_updateHUDInfo", 
    "canShoot", 
    "onDestroy", 
    "setTargetVehicleID", 
    "updateDelayStatus"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._GrinchTargetLockingComponent__initDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._GrinchTargetLockingComponent__isVehicleVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._checkDelayStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._enableCanShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleIDToLock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.GrinchTargetLockingComponent._updateHUDInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.GrinchTargetLockingComponent.canShoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.GrinchTargetLockingComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.GrinchTargetLockingComponent.setTargetVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.GrinchTargetLockingComponent.updateDelayStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTargetLockingComponent.GrinchTargetLockingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### GrinchTargetLockingComponent.NULL_ENTITY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchTargetLockingComponent.VEHICLE_MARKER_UPDATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Vehicles

## Relationships

- GrinchTargetLockingComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchTargetLockingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchTargetLockingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchTargetLockingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchTargetLockingComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchTargetLockingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchTargetLockingComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchTargetLockingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchTargetLockingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchTargetLockingComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchTargetLockingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchTargetLockingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchTargetLockingComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchTargetLockingComponent.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent.setTargetVehicleID (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent._updateHUDInfo (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent.canShoot (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent._onAvatarReady (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent.updateDelayStatus (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent._checkDelayStatus (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent.onDestroy (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent._enableCanShoot (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent._GrinchTargetLockingComponent__isVehicleVisible (Runtime class dictionary)
- GrinchTargetLockingComponent.GrinchTargetLockingComponent - **DECLARES_METHOD** -> GrinchTargetLockingComponent.GrinchTargetLockingComponent._GrinchTargetLockingComponent__initDelayer (Runtime class dictionary)
- GrinchTargetLockingComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- GrinchTargetLockingComponent.Event - **DECLARES_METHOD** -> GrinchTargetLockingComponent.Event.clear (Runtime class dictionary)
- GrinchTargetLockingComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)