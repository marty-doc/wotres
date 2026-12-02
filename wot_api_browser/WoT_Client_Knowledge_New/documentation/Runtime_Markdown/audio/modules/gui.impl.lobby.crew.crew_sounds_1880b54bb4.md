# gui.impl.lobby.crew.crew_sounds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.impl.lobby.crew.crew_sounds
- **Objects:** 25
- **Updated:** 2026-12-02 11:11:25

## Objects

### gui.impl.lobby.crew.crew_sounds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/crew_sounds.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CREW_SOUND_OVERLAY_SPACE", 
    "CREW_SOUND_SPACE", 
    "CommonSoundSpaceSettings", 
    "SOUNDS"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CREW_SOUND_OVERLAY_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CREW_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.crew_sounds.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "CONVERSION_AWARD", 
    "CREW_BOOKS_ENTRANCE", 
    "CREW_CHANGE_ROLE", 
    "CREW_LEARN_CLICK", 
    "CREW_PERK_UPGRADE", 
    "CREW_RESET_PERK_HUGE_LOSS", 
    "CREW_RESET_PERK_NO_LOSS", 
    "CREW_RESET_PERK_SELECTION", 
    "CREW_RESET_PERK_XP_LOSS", 
    "CREW_TANK_CLICK", 
    "CREW_TIPS_ERROR", 
    "CREW_TIPS_NOTIFICATION", 
    "MENTORING_LICENSE_AWARD", 
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "OVERLAY_SOUND_SPACE", 
    "STATE_PLACE", 
    "STATE_PLACE_BARRAKS", 
    "STATE_PLACE_HANGAR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.crew_sounds.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.crew_sounds - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_sounds.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.impl.lobby.crew.crew_sounds - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)