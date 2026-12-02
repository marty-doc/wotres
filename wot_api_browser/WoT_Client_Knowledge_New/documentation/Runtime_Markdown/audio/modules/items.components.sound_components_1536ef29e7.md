# items.components.sound_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/items.components.sound_components
- **Objects:** 41
- **Updated:** 2026-12-02 11:20:11

## Objects

### items.components.sound_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/sound_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "HullAimingSound", 
    "ReflectionMetaclass", 
    "SoundPair", 
    "SoundSiegeModeStateChange", 
    "StatedSounds", 
    "WWTripleSoundConfig", 
    "absolute_import", 
    "namedtuple", 
    "reflectedNamedTuple", 
    "with_metaclass"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.HullAimingSound

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HullAimingSound(lodDist, angleLimitValue, sounds)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "angleLimitValue", 
    "lodDist", 
    "sounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.HullAimingSound._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.HullAimingSound"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.HullAimingSound._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HullAimingSound object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.HullAimingSound"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.HullAimingSound._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HullAimingSound object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.HullAimingSound"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.HullAimingSound.angleLimitValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.HullAimingSound"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.HullAimingSound.lodDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.HullAimingSound"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.HullAimingSound.sounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.HullAimingSound"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.ReflectionMetaclass

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### items.components.sound_components.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.ReflectionMetaclass"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### items.components.sound_components.SoundPair

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SoundPair(PC, NPC)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NPC", 
    "PC", 
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundPair.NPC

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundPair.PC

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundPair._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.SoundPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundPair._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SoundPair object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.SoundPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundPair._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SoundPair object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.SoundPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SoundSiegeModeStateChange(on, off, npcOn, npcOff, isEngine, trigger, unavailable)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isEngine", 
    "npcOff", 
    "npcOn", 
    "off", 
    "on", 
    "trigger", 
    "unavailable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SoundSiegeModeStateChange object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SoundSiegeModeStateChange object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange.isEngine

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange.npcOff

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange.npcOn

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange.off

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange.on

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange.trigger

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.SoundSiegeModeStateChange.unavailable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.SoundSiegeModeStateChange"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.StatedSounds

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StatedSounds(state, underLimitSounds, overLimitSounds)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "overLimitSounds", 
    "state", 
    "underLimitSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.StatedSounds._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.StatedSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.StatedSounds._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StatedSounds object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.StatedSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.StatedSounds._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StatedSounds object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.StatedSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.StatedSounds.overLimitSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.StatedSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.StatedSounds.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.StatedSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.StatedSounds.underLimitSounds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.sound_components.StatedSounds"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.WWTripleSoundConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_WWTripleSoundConfig__eventNames", 
    "_configure", 
    "getEvents", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.sound_components.WWTripleSoundConfig._configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wwsound, wwsoundPC, wwsoundNPC)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.WWTripleSoundConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.sound_components.WWTripleSoundConfig.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.WWTripleSoundConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### items.components.sound_components.WWTripleSoundConfig.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.sound_components.WWTripleSoundConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.sound_components.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.reflectedNamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.sound_components.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

## Relationships

- items.components.sound_components.SoundSiegeModeStateChange - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_METHOD** -> items.components.sound_components.SoundSiegeModeStateChange._make (Runtime class dictionary)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_METHOD** -> items.components.sound_components.SoundSiegeModeStateChange._replace (Runtime class dictionary)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_PROPERTY** -> items.components.sound_components.SoundSiegeModeStateChange.npcOn (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_METHOD** -> items.components.sound_components.SoundSiegeModeStateChange._asdict (Runtime class dictionary)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_PROPERTY** -> items.components.sound_components.SoundSiegeModeStateChange.unavailable (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_PROPERTY** -> items.components.sound_components.SoundSiegeModeStateChange.on (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_PROPERTY** -> items.components.sound_components.SoundSiegeModeStateChange.off (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_PROPERTY** -> items.components.sound_components.SoundSiegeModeStateChange.trigger (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_PROPERTY** -> items.components.sound_components.SoundSiegeModeStateChange.isEngine (Runtime property descriptor)
- items.components.sound_components.SoundSiegeModeStateChange - **DECLARES_PROPERTY** -> items.components.sound_components.SoundSiegeModeStateChange.npcOff (Runtime property descriptor)
- items.components.sound_components.HullAimingSound - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.sound_components.HullAimingSound - **DECLARES_METHOD** -> items.components.sound_components.HullAimingSound._make (Runtime class dictionary)
- items.components.sound_components.HullAimingSound - **DECLARES_PROPERTY** -> items.components.sound_components.HullAimingSound.angleLimitValue (Runtime property descriptor)
- items.components.sound_components.HullAimingSound - **DECLARES_METHOD** -> items.components.sound_components.HullAimingSound._replace (Runtime class dictionary)
- items.components.sound_components.HullAimingSound - **DECLARES_PROPERTY** -> items.components.sound_components.HullAimingSound.lodDist (Runtime property descriptor)
- items.components.sound_components.HullAimingSound - **DECLARES_METHOD** -> items.components.sound_components.HullAimingSound._asdict (Runtime class dictionary)
- items.components.sound_components.HullAimingSound - **DECLARES_PROPERTY** -> items.components.sound_components.HullAimingSound.sounds (Runtime property descriptor)
- items.components.sound_components.SoundPair - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.sound_components.SoundPair - **DECLARES_METHOD** -> items.components.sound_components.SoundPair._replace (Runtime class dictionary)
- items.components.sound_components.SoundPair - **DECLARES_METHOD** -> items.components.sound_components.SoundPair._make (Runtime class dictionary)
- items.components.sound_components.SoundPair - **DECLARES_PROPERTY** -> items.components.sound_components.SoundPair.NPC (Runtime property descriptor)
- items.components.sound_components.SoundPair - **DECLARES_PROPERTY** -> items.components.sound_components.SoundPair.PC (Runtime property descriptor)
- items.components.sound_components.SoundPair - **DECLARES_METHOD** -> items.components.sound_components.SoundPair._asdict (Runtime class dictionary)
- items.components.sound_components.StatedSounds - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.sound_components.StatedSounds - **DECLARES_PROPERTY** -> items.components.sound_components.StatedSounds.underLimitSounds (Runtime property descriptor)
- items.components.sound_components.StatedSounds - **DECLARES_METHOD** -> items.components.sound_components.StatedSounds._make (Runtime class dictionary)
- items.components.sound_components.StatedSounds - **DECLARES_METHOD** -> items.components.sound_components.StatedSounds._replace (Runtime class dictionary)
- items.components.sound_components.StatedSounds - **DECLARES_PROPERTY** -> items.components.sound_components.StatedSounds.state (Runtime property descriptor)
- items.components.sound_components.StatedSounds - **DECLARES_METHOD** -> items.components.sound_components.StatedSounds._asdict (Runtime class dictionary)
- items.components.sound_components.StatedSounds - **DECLARES_PROPERTY** -> items.components.sound_components.StatedSounds.overLimitSounds (Runtime property descriptor)
- items.components.sound_components.WWTripleSoundConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.sound_components.WWTripleSoundConfig - **DECLARES_METHOD** -> items.components.sound_components.WWTripleSoundConfig.isEmpty (Runtime class dictionary)
- items.components.sound_components.WWTripleSoundConfig - **DECLARES_METHOD** -> items.components.sound_components.WWTripleSoundConfig.getEvents (Runtime class dictionary)
- items.components.sound_components.WWTripleSoundConfig - **DECLARES_METHOD** -> items.components.sound_components.WWTripleSoundConfig._configure (Runtime class dictionary)
- items.components.sound_components.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.sound_components.ReflectionMetaclass - **DECLARES_METHOD** -> items.components.sound_components.ReflectionMetaclass.mro (Runtime class dictionary)