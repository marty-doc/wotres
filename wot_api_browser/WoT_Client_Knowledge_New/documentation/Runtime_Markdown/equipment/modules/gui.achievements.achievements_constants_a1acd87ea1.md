# gui.achievements.achievements_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.achievements.achievements_constants
- **Objects:** 9
- **Updated:** 2026-12-02 11:03:48

## Objects

### gui.achievements.achievements_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/achievements/achievements_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Achievements20SystemMessages", 
    "CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_constants.Achievements20SystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EDITING_AVAILABLE", 
    "FIRST_ENTRY", 
    "FIRST_ENTRY_WITHOUT_WTR", 
    "RATING_COMPLETE", 
    "RATING_DOWNGRADE", 
    "RATING_UPGRADE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### gui.achievements.achievements_constants.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.achievements.achievements_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.achievements.achievements_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.achievements.achievements_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.achievements.achievements_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.achievements.achievements_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.achievements.achievements_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.achievements.achievements_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.achievements.achievements_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.achievements.achievements_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.achievements.achievements_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.achievements.achievements_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.achievements.achievements_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.achievements.achievements_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.achievements.achievements_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.achievements.achievements_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.achievements.achievements_constants.Achievements20SystemMessages - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)