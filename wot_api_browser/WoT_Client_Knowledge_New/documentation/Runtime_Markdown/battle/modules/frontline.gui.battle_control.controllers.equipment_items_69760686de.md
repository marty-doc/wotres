# frontline.gui.battle_control.controllers.equipment_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/frontline.gui.battle_control.controllers.equipment_items
- **Objects:** 31
- **Updated:** 2026-12-02 10:59:07

## Objects

### frontline.gui.battle_control.controllers.equipment_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/battle_control/controllers/equipment_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "EQUIPMENT_STAGES", 
    "ResMgr", 
    "_ActivationError", 
    "_EQUIPMENT_CONFIG_PATH", 
    "_FLInspireItem", 
    "_FLRegenerationKit", 
    "_FLStealthRadarItem", 
    "_InspireItem", 
    "_RegenerationKitItem", 
    "_ReplayItem", 
    "_StealthRadarItem", 
    "absolute_import", 
    "getEquipmentWorkingResult", 
    "registerEquipmentItem", 
    "registerFLEquipmentsItems"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES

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

### frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._ActivationError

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

### frontline.gui.battle_control.controllers.equipment_items._ActivationError._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._ActivationError._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ActivationError object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._ActivationError._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ActivationError object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._ActivationError.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._ActivationError.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._EQUIPMENT_CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/item_defs/vehicles/common/equipments/epic_equipments.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, File System and Packages, User Interface

### frontline.gui.battle_control.controllers.equipment_items._FLInspireItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._InspireItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._FLInspireItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._FLInspireItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._StealthRadarItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._InspireItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "canActivate", 
    "getActivationCode", 
    "getAnimationType"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.getActivationCode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.getAnimationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem"
}

**Additional Topics:** Equipment and Consumables, Animation, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem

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

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.canActivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getCooldownPercents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getEntitiesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getReplayTimeRemaining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quantity, stage, timeRemaining, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Replays and Battle Recording

### frontline.gui.battle_control.controllers.equipment_items._StealthRadarItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items.getEquipmentWorkingResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, result, error)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items.registerEquipmentItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentName, itemCls, replayItemCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### frontline.gui.battle_control.controllers.equipment_items.registerFLEquipmentsItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

## Relationships

- frontline.gui.battle_control.controllers.equipment_items._InspireItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._FLInspireItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._InspireItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._FLInspireItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._FLInspireItem.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._StealthRadarItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._ReplayItem.update (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getCooldownPercents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._ReplayItem.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._StealthRadarItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.getActivationCode (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.getAnimationType (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._ActivationError._make (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.equipment_items._ActivationError.ctx (Runtime property descriptor)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._ActivationError._replace (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._ActivationError._asdict (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.equipment_items._ActivationError.key (Runtime property descriptor)
- frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit - **INHERITS** -> gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit.canActivate (Runtime class dictionary)