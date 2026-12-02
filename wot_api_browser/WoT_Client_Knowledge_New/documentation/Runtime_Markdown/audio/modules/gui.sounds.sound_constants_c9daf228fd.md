# gui.sounds.sound_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.sounds.sound_constants
- **Objects:** 16
- **Updated:** 2026-12-02 11:17:38

## Objects

### gui.sounds.sound_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/sounds/sound_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "EnabledStatus", 
    "IS_ADVANCED_LOGGING", 
    "PLAYING_SOUND_CHECK_PERIOD", 
    "SPEAKERS_CONFIG", 
    "SoundFilters", 
    "SoundSystems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.CONST_CONTAINER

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

### gui.sounds.sound_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.EnabledStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED_BY_USER", 
    "ENABLED_DEFAULT", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.EnabledStatus.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_constants.EnabledStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.IS_ADVANCED_LOGGING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.sounds.sound_constants.PLAYING_SOUND_CHECK_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.SPEAKERS_CONFIG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTO_DETECTION", 
    "RANGE", 
    "SPEAKER_SETUP_2_0", 
    "SPEAKER_SETUP_5_1", 
    "SPEAKER_SETUP_7_1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.sounds.sound_constants.SoundFilters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "EMPTY", 
    "FILTERED_HANGAR", 
    "FORT_FILTER", 
    "HANGAR_OVERLAY", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "MARATHON_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.sounds.sound_constants.SoundSystems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "UNKNOWN", 
    "WWISE", 
    "getUserName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.sounds.sound_constants.SoundSystems.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, sysID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.sounds.sound_constants.SoundSystems"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.sounds.sound_constants.SPEAKERS_CONFIG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.sound_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.sound_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.sound_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.sound_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.sound_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.sounds.sound_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.sounds.sound_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.sounds.sound_constants.SoundFilters - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.sound_constants.EnabledStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.sounds.sound_constants.EnabledStatus - **DECLARES_METHOD** -> gui.sounds.sound_constants.EnabledStatus.isEnabled (Runtime class dictionary)
- gui.sounds.sound_constants.SoundSystems - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.sounds.sound_constants.SoundSystems - **DECLARES_METHOD** -> gui.sounds.sound_constants.SoundSystems.getUserName (Runtime class dictionary)