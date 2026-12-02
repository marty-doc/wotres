# uilogging.easy_tank_equip.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.easy_tank_equip.loggers
- **Objects:** 22
- **Updated:** 2026-12-02 11:23:13

## Objects

### uilogging.easy_tank_equip.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/easy_tank_equip/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "EasyTankEquipLogActions", 
    "EasyTankEquipLogItems", 
    "EasyTankEquipLogger", 
    "EasyTankEquipSwapInitiators", 
    "FEATURE", 
    "LOGGING_ITEMS_MAP", 
    "MetricsLogger", 
    "ProposalType", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "json"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "OPEN", 
    "SWAP_SLOTS", 
    "SWITCH_PRESET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "APPLY_BUTTON", 
    "CANCEL_BUTTON", 
    "CONSUMABLES", 
    "CREW", 
    "MAIN_VIEW", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IDS_KEY", 
    "PRESET_NUMBER_KEY", 
    "STATUS_KEY", 
    "createCardInfo", 
    "onCancel", 
    "onSwapSlots", 
    "onSwitchPreset", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.createCardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status, presetNumber, ids)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proposalType, isDndUsed, firstSlotNumber, secondSlotNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proposalType, fromPresetNumber, toPresetNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isApplyBtnClicked, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DRAG_AND_DROP", 
    "SWAP_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

easy_tank_equip

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.MetricsLogger"
}

### uilogging.easy_tank_equip.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.ProposalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONSUMABLES", 
    "CREW", 
    "NONE", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.ProposalType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.loggers.ProposalType"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.easy_tank_equip.loggers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipLogItems._member_type_ (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.ProposalType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.ProposalType - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.ProposalType._member_type_ (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipSwapInitiators._member_type_ (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers - **IMPORTS** -> json (Runtime module namespace reference)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onViewClose (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onSwapSlots (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onSwitchPreset (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onViewOpen (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.createCardInfo (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogger - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipLogger.onCancel (Runtime class dictionary)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions - **DECLARES_METHOD** -> uilogging.easy_tank_equip.loggers.EasyTankEquipLogActions._member_type_ (Runtime class dictionary)