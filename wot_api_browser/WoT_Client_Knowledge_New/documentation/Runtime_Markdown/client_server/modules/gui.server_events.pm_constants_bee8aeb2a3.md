# gui.server_events.pm_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.pm_constants
- **Objects:** 28
- **Updated:** 2026-12-02 11:16:21

## Objects

### gui.server_events.pm_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/pm_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CommonSoundSpaceSettings", 
    "DISCARDABLE_OPERATIONS_IDS", 
    "PAUSABLE_OPERATIONS_IDS", 
    "PERSONAL_MISSIONS_SILENT_SOUND_SPACE", 
    "PERSONAL_MISSIONS_SOUND_SPACE", 
    "PM_BRANCH", 
    "PM_SUIT_OP_PLUGIN_ERR_RESPONSE", 
    "PM_TUTOR_FIELDS", 
    "SOUNDS", 
    "_SOUNDS_PRIORITIES"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.pm_constants.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.PERSONAL_MISSIONS_SILENT_SOUND_SPACE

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.PERSONAL_MISSIONS_SOUND_SPACE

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.PM_SUIT_OP_PLUGIN_ERR_RESPONSE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

WRONG_OPERATION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.PM_TUTOR_FIELDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FIRST_ENTRY_AWARDS_SHOWN", 
    "INITIAL_FAL_COUNT", 
    "MULTIPLE_FAL_SHOWN", 
    "ONE_FAL_SHOWN", 
    "PM2_MULTIPLE_FAL_SHOWN", 
    "PM2_ONE_FAL_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.pm_constants.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AMBIENT", 
    "AWARD_LIST_AWARD_WINDOW", 
    "AWARD_WINDOW", 
    "BRANCH_DEFAULT", 
    "BRANCH_SELECTED", 
    "CHAIN_NAV_CLICK", 
    "COMMON_SOUND_SPACE", 
    "FIRST_RUN_AWARD_APPEARANCE", 
    "FOUR_AWARD_LISTS_RECEIVED", 
    "FREE_AWARD_LIST_SPENT", 
    "MAX_MISSIONS_ZOOM", 
    "MIN_MISSIONS_ZOOM", 
    "MUSIC", 
    "ONE_AWARD_LIST_RECEIVED", 
    "ONE_AWARD_LIST_RECEIVED_CONFIRM", 
    "OPERATION_NAV_CLICK", 
    "OPERATION_NAV_CLICK_ANIMATION", 
    "REGION_CLICK", 
    "RTCP_DEBRIS_CONTROL", 
    "RTCP_MISSIONS_NUMBER", 
    "RTCP_MISSIONS_ZOOM", 
    "RTCP_MISSION_BRANCH", 
    "RTCP_OVERLAY", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_MISSIONS", 
    "TANK_AWARD_WINDOW", 
    "WOMAN_AWARD_WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.pm_constants - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.server_events.pm_constants - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.server_events.pm_constants.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.pm_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.pm_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.server_events.pm_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.pm_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.server_events.pm_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.pm_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.server_events.pm_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.pm_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.server_events.pm_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.pm_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.server_events.pm_constants.CONST_CONTAINER - **DECLARES_METHOD** -> gui.server_events.pm_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.server_events.pm_constants.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.pm_constants.PM_TUTOR_FIELDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.server_events.pm_constants.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.server_events.pm_constants.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.server_events.pm_constants.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.server_events.pm_constants.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.server_events.pm_constants.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.server_events.pm_constants.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)