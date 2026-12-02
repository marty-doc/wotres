# grinch.gui.battle_control.controllers.equipment_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.gui.battle_control.controllers.equipment_ctrl
- **Objects:** 66
- **Updated:** 2026-12-02 11:00:21

## Objects

### grinch.gui.battle_control.controllers.equipment_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_control/controllers/equipment_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BigWorld", 
    "EQUIPMENT_STAGES", 
    "EquipmentsReplayPlayer", 
    "GrinchAbilities", 
    "GrinchEquipmentsController", 
    "GrinchReplayEquipmentsController", 
    "Math", 
    "Optional", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_ActivationError", 
    "_GrinchAimingVisualScriptItem", 
    "_GrinchCameraDirectionAimingVisualScriptItem", 
    "_GrinchReplayItem", 
    "_GrinchVisualScriptItem", 
    "_ReplayItem", 
    "_VisualScriptItem", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "equipment_ctrl", 
    "forEach", 
    "getShotTargetInfo", 
    "logging", 
    "registerController", 
    "registerEquipmentItem", 
    "registerEquipmentsItems"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_EquipmentsReplayPlayer__callbackID", 
    "_EquipmentsReplayPlayer__callbackTimeID", 
    "_EquipmentsReplayPlayer__percentGetters", 
    "_EquipmentsReplayPlayer__percents", 
    "_EquipmentsReplayPlayer__tick", 
    "_EquipmentsReplayPlayer__tickInSeconds", 
    "_EquipmentsReplayPlayer__timeGetters", 
    "_EquipmentsReplayPlayer__timeLoop", 
    "_EquipmentsReplayPlayer__timeLoopInSeconds", 
    "_EquipmentsReplayPlayer__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "setEquipment"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.createItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.setEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.GrinchAbilities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_doChangeSetting"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController._doChangeSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.GrinchReplayEquipmentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
    "grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl.Tuple"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ActivationError(key, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ActivationError object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ActivationError object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getAimingControlMode", 
    "setLocked"
  ], 
  "bases": [
    "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem._getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem.setLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "activate"
  ], 
  "bases": [
    "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Camera and View, Entities and Components

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem.activate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Camera and View, Entities and Components

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchReplayItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_animationType", 
    "_descriptor", 
    "_index", 
    "_isLocked", 
    "_prevQuantity", 
    "_prevStage", 
    "_quantity", 
    "_serverPrevStage", 
    "_stage", 
    "_tags", 
    "_timeRemaining", 
    "_totalTime", 
    "canActivate", 
    "getQuantity", 
    "getTimeRemaining", 
    "getTotalTime", 
    "isLocked", 
    "setLocked"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getTimeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getTotalTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.setLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ReplayItem__cooldownTime", 
    "canActivate", 
    "getCooldownPercents", 
    "getEntitiesIterator", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getCooldownPercents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getReplayTimeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getAimingControlMode", 
    "_getComponent", 
    "_getErrorMsg", 
    "canActivate", 
    "canDeactivate", 
    "deactivate", 
    "getAnimationType", 
    "getEntitiesIterator", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getAimingControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getErrorMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.canDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Animation, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.updateMapCase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl._logger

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

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Logging and Diagnostics

### grinch.gui.battle_control.controllers.equipment_ctrl.forEach

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.getShotTargetInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, preferredTargetPoint, gunRotator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.registerController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.registerEquipmentItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, itemCls, replayItemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### grinch.gui.battle_control.controllers.equipment_ctrl.registerEquipmentsItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

## Relationships

- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchReplayEquipmentsController - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchReplayEquipmentsController - **INHERITS** -> grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.update (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.getCooldownPercents (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._ReplayItem.canActivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchAbilities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._make (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError.ctx (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._replace (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError._asdict (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError - **DECLARES_PROPERTY** -> grinch.gui.battle_control.controllers.equipment_ctrl._ActivationError.key (Runtime property descriptor)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem - **INHERITS** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem.setLocked (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchAimingVisualScriptItem._getAimingControlMode (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem - **INHERITS** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchCameraDirectionAimingVisualScriptItem.activate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl - **IMPORTS** -> gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.Tuple - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.Tuple._gorg (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl - **IMPORTS** -> Math (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.clear (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSetting (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.createItem (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.setEquipment (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.canActivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.battle_control.controllers.equipment_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl.GrinchEquipmentsController._doChangeSetting (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getQuantity (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.setLocked (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.isLocked (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getTotalTime (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.getTimeRemaining (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._GrinchVisualScriptItem.canActivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getComponent (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.getEntitiesIterator (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.deactivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.update (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.updateMapCase (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getAimingControlMode (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem._getErrorMsg (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.canActivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.canDeactivate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem - **DECLARES_METHOD** -> grinch.gui.battle_control.controllers.equipment_ctrl._VisualScriptItem.getAnimationType (Runtime class dictionary)