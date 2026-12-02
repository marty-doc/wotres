# gui.impl.lobby.hangar.random.sound_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.impl.lobby.hangar.random.sound_manager
- **Objects:** 25
- **Updated:** 2026-12-02 11:12:22

## Objects

### gui.impl.lobby.hangar.random.sound_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/random/sound_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL_VEHICLES_SOUND_SPACE", 
    "CommonSoundSpaceSettings", 
    "EASY_TANK_EQUIP_SOUND_SPACE", 
    "HangarSoundStates", 
    "PLAY_LISTS_SOUND_SPACE", 
    "RANDOM_HANGAR_SOUND_SPACE", 
    "SOUND_ALL_VEHICLES_ENTERED", 
    "SOUND_ALL_VEHICLES_EXITED", 
    "States", 
    "StatesGroup", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.ALL_VEHICLES_SOUND_SPACE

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
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.random.sound_manager.EASY_TANK_EQUIP_SOUND_SPACE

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.sound_manager.HangarSoundStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL_VEHICLES_OFF", 
    "ALL_VEHICLES_ON", 
    "PLACE", 
    "PLACE_GARAGE", 
    "SPACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.HangarSoundStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.random.sound_manager.HangarSoundStates"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.PLAY_LISTS_SOUND_SPACE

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
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.RANDOM_HANGAR_SOUND_SPACE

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.SOUND_ALL_VEHICLES_ENTERED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui_space_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.sound_manager.SOUND_ALL_VEHICLES_EXITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui_space_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.random.sound_manager.States

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.random.sound_manager.StatesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.random.sound_manager - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.random.sound_manager - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.random.sound_manager - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.random.sound_manager.StatesGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.random.sound_manager.HangarSoundStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.random.sound_manager.HangarSoundStates - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.sound_manager.HangarSoundStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.random.sound_manager - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.random.sound_manager.States - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.random.sound_manager.CommonSoundSpaceSettings.priorities (Runtime property descriptor)