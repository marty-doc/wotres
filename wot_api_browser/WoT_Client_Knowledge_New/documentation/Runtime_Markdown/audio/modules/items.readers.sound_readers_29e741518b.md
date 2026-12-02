# items.readers.sound_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/items.readers.sound_readers
- **Objects:** 8
- **Updated:** 2026-12-02 11:20:17

## Objects

### items.readers.sound_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/sound_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "ResMgr", 
    "SoftException", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "intern", 
    "math", 
    "readHullAimingSound", 
    "readSoundSiegeModeStateChange", 
    "readWWTripleSoundConfig", 
    "shared_readers", 
    "sound_components", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.sound_readers.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### items.readers.sound_readers.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### items.readers.sound_readers.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### items.readers.sound_readers.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### items.readers.sound_readers.readHullAimingSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### items.readers.sound_readers.readSoundSiegeModeStateChange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### items.readers.sound_readers.readWWTripleSoundConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

## Relationships

- items.readers.sound_readers - **IMPORTS** -> items.readers.shared_readers (Runtime module namespace reference)
- items.readers.sound_readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.readers.sound_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.sound_readers - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.readers.sound_readers - **IMPORTS** -> typing (Runtime module namespace reference)
- items.readers.sound_readers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.readers.sound_readers - **IMPORTS** -> items.components.sound_components (Runtime module namespace reference)
- items.readers.sound_readers - **IMPORTS** -> math (Runtime module namespace reference)