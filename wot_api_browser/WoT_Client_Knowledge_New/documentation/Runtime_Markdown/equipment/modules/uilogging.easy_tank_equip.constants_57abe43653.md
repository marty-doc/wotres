# uilogging.easy_tank_equip.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.easy_tank_equip.constants
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:13

## Objects

### uilogging.easy_tank_equip.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/easy_tank_equip/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EasyTankEquipLogActions", 
    "EasyTankEquipLogItems", 
    "EasyTankEquipSwapInitiators", 
    "Enum", 
    "FEATURE", 
    "ITEM_TYPES", 
    "ITEM_TYPE_NAMES", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.EasyTankEquipLogActions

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.EasyTankEquipLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.constants.EasyTankEquipLogActions"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.EasyTankEquipLogItems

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.EasyTankEquipLogItems._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.constants.EasyTankEquipLogItems"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.easy_tank_equip.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

easy_tank_equip

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.easy_tank_equip.constants.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

## Relationships

- uilogging.easy_tank_equip.constants.EasyTankEquipLogItems - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipLogItems - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipLogItems - **DECLARES_METHOD** -> uilogging.easy_tank_equip.constants.EasyTankEquipLogItems._member_type_ (Runtime class dictionary)
- uilogging.easy_tank_equip.constants.EasyTankEquipLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipLogActions - **DECLARES_METHOD** -> uilogging.easy_tank_equip.constants.EasyTankEquipLogActions._member_type_ (Runtime class dictionary)
- uilogging.easy_tank_equip.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.Enum - **DECLARES_METHOD** -> uilogging.easy_tank_equip.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.easy_tank_equip.constants.Enum - **DECLARES_METHOD** -> uilogging.easy_tank_equip.constants.Enum._convert (Runtime class dictionary)
- uilogging.easy_tank_equip.constants - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators - **DECLARES_METHOD** -> uilogging.easy_tank_equip.constants.EasyTankEquipSwapInitiators._member_type_ (Runtime class dictionary)