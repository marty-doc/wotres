# gui.shared.sound_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.shared.sound_helpers
- **Objects:** 10
- **Updated:** 2026-12-02 11:17:09

## Objects

### gui.shared.sound_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/sound_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "SliderSoundEvents", 
    "SoundGroups", 
    "WWISE", 
    "absolute_import", 
    "division", 
    "playSliderUpdateSound"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.sound_helpers.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.sound_helpers.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.sound_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.sound_helpers.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.sound_helpers.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.sound_helpers.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.sound_helpers.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.sound_helpers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.sound_helpers.SliderSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "RTPC_PROGRESS_BAR", 
    "SLIDER_SINGLE_MINUS", 
    "SLIDER_SINGLE_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.sound_helpers.playSliderUpdateSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (oldCount, newCount, totalCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.shared.sound_helpers.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.sound_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.sound_helpers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.sound_helpers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.sound_helpers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.sound_helpers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.sound_helpers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.sound_helpers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.sound_helpers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.sound_helpers - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.shared.sound_helpers.SliderSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.sound_helpers - **IMPORTS** -> SoundGroups (Runtime module namespace reference)