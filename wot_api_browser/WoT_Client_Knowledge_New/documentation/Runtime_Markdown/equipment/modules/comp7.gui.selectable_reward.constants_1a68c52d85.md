# comp7.gui.selectable_reward.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.selectable_reward.constants
- **Objects:** 6
- **Updated:** 2026-12-02 10:58:26

## Objects

### comp7.gui.selectable_reward.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/selectable_reward/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Enum", 
    "Features", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.constants.Enum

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

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.constants.Enum"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.constants.Enum"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.constants.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### comp7.gui.selectable_reward.constants.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.selectable_reward.constants.Features"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- comp7.gui.selectable_reward.constants.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.selectable_reward.constants.Features - **DECLARES_METHOD** -> comp7.gui.selectable_reward.constants.Features._member_type_ (Runtime class dictionary)
- comp7.gui.selectable_reward.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.selectable_reward.constants.Enum - **DECLARES_METHOD** -> comp7.gui.selectable_reward.constants.Enum._member_type_ (Runtime class dictionary)
- comp7.gui.selectable_reward.constants.Enum - **DECLARES_METHOD** -> comp7.gui.selectable_reward.constants.Enum._convert (Runtime class dictionary)