# gui.impl.lobby.battle_matters.battle_matters_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_matters.battle_matters_constants
- **Objects:** 9
- **Updated:** 2026-12-02 11:10:32

## Objects

### gui.impl.lobby.battle_matters.battle_matters_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_matters/battle_matters_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CARDS_CONFIG_XML_PATH", 
    "Enum", 
    "QuestCardSections", 
    "SequenceNumber", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_constants.CARDS_CONFIG_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/battle_matters_cards.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_constants.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_constants.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_constants.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_constants.QuestCardSections

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ID", 
    "LESSON_ID", 
    "SWF_PATH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_constants.QuestCardSections._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_constants.QuestCardSections"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_matters.battle_matters_constants.SequenceNumber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "MIDDLE", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_matters.battle_matters_constants.SequenceNumber._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_constants.SequenceNumber"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_matters.battle_matters_constants.QuestCardSections - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_constants.QuestCardSections - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_constants.QuestCardSections._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_constants.SequenceNumber - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_constants.SequenceNumber - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_constants.SequenceNumber._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_constants.Enum - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_constants.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_constants.Enum - **DECLARES_METHOD** -> gui.impl.lobby.battle_matters.battle_matters_constants.Enum._convert (Runtime class dictionary)