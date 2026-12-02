# uilogging.vehicle_mechanics.low_charge_shot.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.vehicle_mechanics.low_charge_shot.logger
- **Objects:** 15
- **Updated:** 2026-12-02 11:23:16

## Objects

### uilogging.vehicle_mechanics.low_charge_shot.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/vehicle_mechanics/low_charge_shot/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CommonLogActions", 
    "FEATURE_LOW_CHARGE_SHOT", 
    "LOW_CHARGE_SHOT_SCREEN", 
    "LowChargeShotItems", 
    "LowChargeShotUILogger", 
    "MetricsLogger", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "KEYDOWN", 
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

### uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.FEATURE_LOW_CHARGE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

low_charge_shot

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.LOW_CHARGE_SHOT_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_gui

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems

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

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onAlmostFinishedClicked", 
    "onAlmostFinishedEnded", 
    "onAlmostFinishedStarted"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger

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

### uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger"
}

### uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Vehicles

### uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Vehicles

## Relationships

- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotItems._member_type_ (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.logger.CommonLogActions._member_type_ (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedEnded (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedStarted (Runtime class dictionary)
- uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger - **DECLARES_METHOD** -> uilogging.vehicle_mechanics.low_charge_shot.logger.LowChargeShotUILogger.onAlmostFinishedClicked (Runtime class dictionary)