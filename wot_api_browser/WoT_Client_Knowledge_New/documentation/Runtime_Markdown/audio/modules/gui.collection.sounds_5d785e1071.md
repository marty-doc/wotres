# gui.collection.sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.collection.sounds
- **Objects:** 6
- **Updated:** 2026-12-02 11:04:54

## Objects

### gui.collection.sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Enum", 
    "Sounds"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.sounds.Enum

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

### gui.collection.sounds.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.sounds.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.sounds.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.sounds.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.collection.sounds.Sounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "REWARD_SCREEN", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_TASKS", 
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

### gui.collection.sounds.Sounds._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.collection.sounds.Sounds"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.collection.sounds.Sounds - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.collection.sounds.Sounds - **DECLARES_METHOD** -> gui.collection.sounds.Sounds._member_type_ (Runtime class dictionary)
- gui.collection.sounds.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.collection.sounds.Enum - **DECLARES_METHOD** -> gui.collection.sounds.Enum._member_type_ (Runtime class dictionary)
- gui.collection.sounds.Enum - **DECLARES_METHOD** -> gui.collection.sounds.Enum._convert (Runtime class dictionary)