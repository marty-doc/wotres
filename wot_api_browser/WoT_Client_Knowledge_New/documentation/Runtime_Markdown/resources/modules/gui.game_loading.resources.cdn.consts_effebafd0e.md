# gui.game_loading.resources.cdn.consts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.game_loading.resources.cdn.consts
- **Objects:** 12
- **Updated:** 2026-12-02 11:05:41

## Objects

### gui.game_loading.resources.cdn.consts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/resources/cdn/consts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CDN_CACHE_SYNC_TIMEOUT", 
    "DOWNLOAD_SLIDES_MULTIPLAYER", 
    "MAX_CONFIG_SEQUENCES_COUNT", 
    "MAX_CONFIG_SEQUENCE_SLIDES_COUNT", 
    "MIN_SLIDES_COUNT_TO_VIEW", 
    "NEWBIES_BATTLES_LIMIT", 
    "SequenceCohorts", 
    "SequenceOrders", 
    "enum", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.consts.CDN_CACHE_SYNC_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

300.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.resources.cdn.consts.DOWNLOAD_SLIDES_MULTIPLAYER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.consts.MAX_CONFIG_SEQUENCES_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.consts.MAX_CONFIG_SEQUENCE_SLIDES_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

250

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.consts.MIN_SLIDES_COUNT_TO_VIEW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_loading.resources.cdn.consts.NEWBIES_BATTLES_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.consts.SequenceCohorts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "NEWBIES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDefaults"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.consts.SequenceCohorts._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.consts.SequenceCohorts"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.consts.SequenceCohorts.getDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.consts.SequenceCohorts"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.consts.SequenceOrders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "RANDOM", 
    "SUBSEQUENTLY", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.consts.SequenceOrders._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.consts.SequenceOrders"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.game_loading.resources.cdn.consts.SequenceOrders - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.consts.SequenceOrders - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.consts.SequenceOrders - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.consts.SequenceOrders._member_type_ (Runtime class dictionary)
- gui.game_loading.resources.cdn.consts - **IMPORTS** -> enum (Runtime module namespace reference)
- gui.game_loading.resources.cdn.consts - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.resources.cdn.consts.SequenceCohorts - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.consts.SequenceCohorts - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.consts.SequenceCohorts - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.consts.SequenceCohorts._member_type_ (Runtime class dictionary)
- gui.game_loading.resources.cdn.consts.SequenceCohorts - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.consts.SequenceCohorts.getDefaults (Runtime class dictionary)