# gui.game_control.gc_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.gc_constants
- **Objects:** 11
- **Updated:** 2026-12-02 11:05:19

## Objects

### gui.game_control.gc_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/gc_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BROWSER", 
    "CONST_CONTAINER", 
    "PROMO", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.BROWSER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SIZE", 
    "VIDEO_SIZE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.CONST_CONTAINER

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

**Additional Topics:** User Interface

### gui.game_control.gc_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gc_constants.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.PROMO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "TEMPLATE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.gc_constants.PROMO.TEMPLATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.gc_constants.PROMO"
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.gc_constants.PROMO - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.gc_constants.PROMO - **DECLARES_METHOD** -> gui.game_control.gc_constants.PROMO.TEMPLATE (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.gc_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.game_control.gc_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.game_control.gc_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.game_control.gc_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.game_control.gc_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.game_control.gc_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.game_control.gc_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.game_control.gc_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.game_control.gc_constants.BROWSER - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)