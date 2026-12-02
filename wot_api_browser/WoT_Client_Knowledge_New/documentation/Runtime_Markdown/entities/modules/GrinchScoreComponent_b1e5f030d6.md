# GrinchScoreComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchScoreComponent
- **Objects:** 33
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchScoreComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchScoreComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CGF", 
    "DynamicScriptComponent", 
    "Event", 
    "GrinchScoreComponent", 
    "_cancelPairs", 
    "_diff", 
    "_logger", 
    "_unpackIdValue", 
    "absolute_import", 
    "logging", 
    "splitVehiclePresentPoints", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### GrinchScoreComponent.DynamicScriptComponent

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

### GrinchScoreComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchScoreComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchScoreComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_GrinchScoreComponent__refreshCarriedPresents", 
    "_GrinchScoreComponent__reportPresentsToSounds", 
    "_GrinchScoreComponent__resetPresentLogPivot", 
    "_onAvatarReady", 
    "getStandingPresents", 
    "getTeamScore", 
    "getVehicleLimit", 
    "getVehiclePoints", 
    "getVehiclePresents", 
    "getVehicleTotalScore", 
    "onDestroy", 
    "set_teamPresentLog", 
    "set_teamScore", 
    "set_vehicleLimits", 
    "set_vehiclePoints", 
    "set_vehicleTotalScore"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__refreshCarriedPresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__reportPresentsToSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__resetPresentLogPivot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent.getStandingPresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent.getTeamScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent.getVehicleLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### GrinchScoreComponent.GrinchScoreComponent.getVehiclePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### GrinchScoreComponent.GrinchScoreComponent.getVehiclePresents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### GrinchScoreComponent.GrinchScoreComponent.getVehicleTotalScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### GrinchScoreComponent.GrinchScoreComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent.set_teamPresentLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent.set_teamScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.GrinchScoreComponent.set_vehicleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### GrinchScoreComponent.GrinchScoreComponent.set_vehiclePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### GrinchScoreComponent.GrinchScoreComponent.set_vehicleTotalScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchScoreComponent.GrinchScoreComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### GrinchScoreComponent._cancelPairs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (log_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent._diff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (old, new)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent._logger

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

### GrinchScoreComponent._unpackIdValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entries)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchScoreComponent.splitVehiclePresentPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (presents)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- GrinchScoreComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- GrinchScoreComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchScoreComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchScoreComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchScoreComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchScoreComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchScoreComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchScoreComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchScoreComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchScoreComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchScoreComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchScoreComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchScoreComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchScoreComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchScoreComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchScoreComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchScoreComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchScoreComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchScoreComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- GrinchScoreComponent.GrinchScoreComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.set_vehicleTotalScore (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.set_vehiclePoints (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__resetPresentLogPivot (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.getStandingPresents (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.set_vehicleLimits (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.set_teamScore (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.getVehiclePoints (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.set_teamPresentLog (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.getTeamScore (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent._onAvatarReady (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.getVehicleTotalScore (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__reportPresentsToSounds (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.onDestroy (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.getVehicleLimit (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent._GrinchScoreComponent__refreshCarriedPresents (Runtime class dictionary)
- GrinchScoreComponent.GrinchScoreComponent - **DECLARES_METHOD** -> GrinchScoreComponent.GrinchScoreComponent.getVehiclePresents (Runtime class dictionary)
- GrinchScoreComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- GrinchScoreComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- GrinchScoreComponent - **IMPORTS** -> Event (Runtime module namespace reference)
- GrinchScoreComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)