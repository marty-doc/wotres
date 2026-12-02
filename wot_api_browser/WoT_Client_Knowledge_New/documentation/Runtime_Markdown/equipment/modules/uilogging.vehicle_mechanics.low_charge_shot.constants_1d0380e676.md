# uilogging.vehicle_mechanics.low_charge_shot.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.vehicle_mechanics.low_charge_shot.constants
- **Objects:** 8
- **Updated:** 2026-12-02 11:23:16

## Objects

### uilogging.vehicle_mechanics.low_charge_shot.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/vehicle_mechanics/low_charge_shot/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Enum", 
    "FEATURE_LOW_CHARGE_SHOT", 
    "LOW_CHARGE_SHOT_SCREEN", 
    "LowChargeShotItems", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.constants.Enum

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

### uilogging.vehicle_mechanics.low_charge_shot.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.constants.FEATURE_LOW_CHARGE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

low_charge_shot

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.constants.LOW_CHARGE_SHOT_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_gui

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AIMING_CIRCLE", 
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

### uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

## Relationships

- uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.constants.LowChargeShotItems._member_type_ (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.constants.Enum - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.constants.Enum - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.constants.Enum._convert (Runtime class dictionary)