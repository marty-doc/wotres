# TriggersManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/TriggersManager
- **Objects:** 34
- **Updated:** 2026-12-02 10:57:07

## Objects

### TriggersManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TriggersManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "ITriggerListener", 
    "LOG_CURRENT_EXCEPTION", 
    "Math", 
    "PlayerEvents", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "absolute_import", 
    "g_manager", 
    "init", 
    "isPlayerAvatar", 
    "itervalues", 
    "math", 
    "viewitems", 
    "viewvalues"
  ]
}

### TriggersManager.ARENA_PERIOD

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

**Additional Topics:** Battle Logic

### TriggersManager.ITriggerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### TriggersManager.ITriggerListener.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.ITriggerListener"
}

**Additional Topics:** Events and Handlers

### TriggersManager.ITriggerListener.onTriggerDeactivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.ITriggerListener"
}

**Additional Topics:** Events and Handlers

### TriggersManager.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### TriggersManager.TRIGGER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### TriggersManager.TriggersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "UPDATE_PERIOD", 
    "_TriggersManager__getAimTriggerActivationStatus", 
    "_TriggersManager__getAreaTriggerActivationStatus", 
    "_TriggersManager__onArenaPeriodChange", 
    "activateTrigger", 
    "addListener", 
    "addTrigger", 
    "clearTriggers", 
    "deactivateTrigger", 
    "delListener", 
    "delTrigger", 
    "destroy", 
    "enable", 
    "fireTrigger", 
    "fireTriggerInstantly", 
    "getDistanceToTrigger", 
    "getTriggerPosition", 
    "isActive", 
    "isAutoTriggerActive", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### TriggersManager.TriggersManager._TriggersManager__getAimTriggerActivationStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, camera, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager._TriggersManager__getAreaTriggerActivationStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, params, wasActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager._TriggersManager__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

**Additional Topics:** Battle Logic

### TriggersManager.TriggersManager.activateTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

**Additional Topics:** Events and Handlers

### TriggersManager.TriggersManager.addTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tType, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.clearTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keepTriggersFromMap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.deactivateTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.delListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

**Additional Topics:** Events and Handlers

### TriggersManager.TriggersManager.delTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

**Additional Topics:** Damage and Destruction

### TriggersManager.TriggersManager.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.fireTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.fireTriggerInstantly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.getDistanceToTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tType, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.getTriggerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tType, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.isAutoTriggerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tType, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.TriggersManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TriggersManager.TriggersManager"
}

### TriggersManager.g_manager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    {
      "name": "_TriggersManager__isEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_TriggersManager__activeManualTriggers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_TriggersManager__autoTriggers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_TriggersManager__explodePoints", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_TriggersManager__isOnArena", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_TriggersManager__previousCurrentVehicleID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_TriggersManager__cbID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_TriggersManager__listeners", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_TriggersManager__shotPoints", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_TriggersManager__activeAutoTriggers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_TriggersManager__nextTriggerId", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_TriggersManager__pendingManualTriggers", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "TriggersManager.TriggersManager"
}

### TriggersManager.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### TriggersManager.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### TriggersManager.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### TriggersManager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### TriggersManager.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- TriggersManager.ITriggerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TriggersManager.ITriggerListener - **DECLARES_METHOD** -> TriggersManager.ITriggerListener.onTriggerActivated (Runtime class dictionary)
- TriggersManager.ITriggerListener - **DECLARES_METHOD** -> TriggersManager.ITriggerListener.onTriggerDeactivated (Runtime class dictionary)
- TriggersManager - **EXPOSES_RUNTIME_INSTANCE** -> TriggersManager.TriggersManager (Instance found in module global namespace)
- TriggersManager - **IMPORTS** -> PlayerEvents (Runtime module namespace reference)
- TriggersManager.TriggersManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.delListener (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager._TriggersManager__getAimTriggerActivationStatus (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.enable (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.isAutoTriggerActive (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.deactivateTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager._TriggersManager__getAreaTriggerActivationStatus (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.addListener (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.update (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.fireTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.fireTriggerInstantly (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.clearTriggers (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.delTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.addTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.isEnabled (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.activateTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.getDistanceToTrigger (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.getTriggerPosition (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_PROPERTY** -> TriggersManager.TriggersManager.isActive (Runtime property descriptor)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager.destroy (Runtime class dictionary)
- TriggersManager.TriggersManager - **DECLARES_METHOD** -> TriggersManager.TriggersManager._TriggersManager__onArenaPeriodChange (Runtime class dictionary)
- TriggersManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- TriggersManager.TRIGGER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TriggersManager - **IMPORTS** -> Math (Runtime module namespace reference)
- TriggersManager - **IMPORTS** -> math (Runtime module namespace reference)