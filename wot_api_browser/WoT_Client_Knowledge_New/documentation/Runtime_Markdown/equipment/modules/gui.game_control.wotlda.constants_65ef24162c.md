# gui.game_control.wotlda.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.wotlda.constants
- **Objects:** 14
- **Updated:** 2026-12-02 11:05:38

## Objects

### gui.game_control.wotlda.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wotlda/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "EQUIPMENT_ARCHETYPE_1", 
    "EQUIPMENT_ARCHETYPE_2", 
    "EQUIPMENT_ARCHETYPE_3", 
    "ExpectedArchetypes", 
    "LAST_UPDATE_TIMESTAMP", 
    "LOADOUT_USAGE_PERCENTAGE", 
    "OptDeviceAssistType", 
    "SupportedWTRRange", 
    "SupportedWotldaLoadoutType", 
    "absolute_import", 
    "enum", 
    "listvalues"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.EQUIPMENT_ARCHETYPE_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

equipment_archetype_id_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.EQUIPMENT_ARCHETYPE_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

equipment_archetype_id_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.EQUIPMENT_ARCHETYPE_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

equipment_archetype_id_3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.LAST_UPDATE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

updated_at

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.LOADOUT_USAGE_PERCENTAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

usage_percentage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.OptDeviceAssistType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.OptDeviceAssistType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.constants.OptDeviceAssistType"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.SupportedWTRRange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GOLD", 
    "LEGEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "allRanges"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.SupportedWTRRange._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.constants.SupportedWTRRange"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.SupportedWTRRange.allRanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.constants.SupportedWTRRange"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.SupportedWotldaLoadoutType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.SupportedWotldaLoadoutType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.constants.SupportedWotldaLoadoutType"
}

**Additional Topics:** User Interface

### gui.game_control.wotlda.constants.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.wotlda.constants.SupportedWTRRange - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.constants.SupportedWTRRange - **DECLARES_METHOD** -> gui.game_control.wotlda.constants.SupportedWTRRange._member_type_ (Runtime class dictionary)
- gui.game_control.wotlda.constants.SupportedWTRRange - **DECLARES_METHOD** -> gui.game_control.wotlda.constants.SupportedWTRRange.allRanges (Runtime class dictionary)
- gui.game_control.wotlda.constants - **IMPORTS** -> enum (Runtime module namespace reference)
- gui.game_control.wotlda.constants.OptDeviceAssistType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.constants.OptDeviceAssistType - **DECLARES_METHOD** -> gui.game_control.wotlda.constants.OptDeviceAssistType._member_type_ (Runtime class dictionary)
- gui.game_control.wotlda.constants.SupportedWotldaLoadoutType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.constants.SupportedWotldaLoadoutType - **DECLARES_METHOD** -> gui.game_control.wotlda.constants.SupportedWotldaLoadoutType._member_type_ (Runtime class dictionary)