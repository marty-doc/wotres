# items.readers.tankmen_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.readers.tankmen_readers
- **Objects:** 16
- **Updated:** 2026-12-02 11:20:17

## Objects

### items.readers.tankmen_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/tankmen_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_WEB", 
    "ResMgr", 
    "_parseIcon", 
    "_parseName", 
    "_readGroupRoles", 
    "_readGroupTags", 
    "_readIDs", 
    "_readNationConfigSection", 
    "_readRanks", 
    "_readRoleRanks", 
    "_readTankmenGroup", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "intern", 
    "readLoreConfig", 
    "readNationConfig", 
    "shared_components", 
    "skills_constants", 
    "tankmen_components"
  ]
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Vehicles

### items.readers.tankmen_readers.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers._parseIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers._parseName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers._readGroupRoles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers._readGroupTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers._readIDs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers._readNationConfigSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles, XML and Game Configuration

### items.readers.tankmen_readers._readRanks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, subsections)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers._readRoleRanks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, ranks)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers._readTankmenGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, groupName, subsection, firstNames, lastNames, icons)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.readers.tankmen_readers.intern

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

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### items.readers.tankmen_readers.readLoreConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

### items.readers.tankmen_readers.readNationConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

## Relationships

- items.readers.tankmen_readers - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.readers.tankmen_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.tankmen_readers - **IMPORTS** -> items.components.tankmen_components (Runtime module namespace reference)
- items.readers.tankmen_readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.readers.tankmen_readers - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- items.readers.tankmen_readers - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)