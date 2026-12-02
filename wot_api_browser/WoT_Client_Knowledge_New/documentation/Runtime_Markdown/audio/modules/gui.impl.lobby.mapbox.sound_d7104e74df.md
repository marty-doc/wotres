# gui.impl.lobby.mapbox.sound

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/gui.impl.lobby.mapbox.sound
- **Objects:** 24
- **Updated:** 2026-12-02 11:12:31

## Objects

### gui.impl.lobby.mapbox.sound

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mapbox/sound.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CommonSoundSpaceSettings", 
    "Enum", 
    "MapBoxSounds", 
    "Sounds", 
    "WWISE", 
    "getMapboxViewSoundSpace", 
    "playSound"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommonSoundSpaceSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.autoStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.enterEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.entranceStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.exitEvent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.exitStates

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.parentSpace

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.persistentSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.priorities

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.stoppableSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.sound.Enum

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

### gui.impl.lobby.mapbox.sound.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.sound.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mapbox.sound.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.sound.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mapbox.sound.MapBoxSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "REWARD_SCREEN", 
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

### gui.impl.lobby.mapbox.sound.MapBoxSounds._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.sound.MapBoxSounds"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mapbox.sound.Sounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "OVERLAY_HANGAR_GENERAL", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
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

### gui.impl.lobby.mapbox.sound.Sounds._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.sound.Sounds"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mapbox.sound.getMapboxViewSoundSpace

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enterEvent=, exitEvent=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mapbox.sound.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mapbox.sound.Sounds - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mapbox.sound.Sounds - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.sound.Sounds._member_type_ (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.impl.lobby.mapbox.sound.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.sound.Enum - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.sound.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.Enum - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.sound.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._make (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.name (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.sound.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- gui.impl.lobby.mapbox.sound.MapBoxSounds - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mapbox.sound.MapBoxSounds - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.sound.MapBoxSounds._member_type_ (Runtime class dictionary)