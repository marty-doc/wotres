# battle_royale.gui.impl.gen.view_models.views.lobby.enums

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.impl.gen.view_models.views.lobby.enums
- **Objects:** 8
- **Updated:** 2026-12-02 10:57:38

## Objects

### battle_royale.gui.impl.gen.view_models.views.lobby.enums

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/enums.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CoinType", 
    "Enum", 
    "SubMode"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.CoinType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BRCOIN", 
    "STPCOIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.CoinType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.enums.CoinType"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.SubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "STPATRICK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.gen.view_models.views.lobby.enums.SubMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.gen.view_models.views.lobby.enums.SubMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- battle_royale.gui.impl.gen.view_models.views.lobby.enums.SubMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.SubMode - **DECLARES_METHOD** -> battle_royale.gui.impl.gen.view_models.views.lobby.enums.SubMode._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.CoinType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.CoinType - **DECLARES_METHOD** -> battle_royale.gui.impl.gen.view_models.views.lobby.enums.CoinType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum - **DECLARES_METHOD** -> battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum - **DECLARES_METHOD** -> battle_royale.gui.impl.gen.view_models.views.lobby.enums.Enum._convert (Runtime class dictionary)