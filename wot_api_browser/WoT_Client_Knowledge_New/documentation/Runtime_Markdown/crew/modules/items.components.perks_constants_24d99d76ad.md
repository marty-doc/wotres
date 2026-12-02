# items.components.perks_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.components.perks_constants
- **Objects:** 11
- **Updated:** 2026-12-02 11:20:09

## Objects

### items.components.perks_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/perks_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "PERKS_XML_FILE", 
    "PERK_BONUS_VALUE_PRECISION", 
    "POINT_BLAST_DISTANCE", 
    "PerkIDs", 
    "PerkMasks", 
    "PerkState", 
    "PerkTags", 
    "SKIP_SE_PERKS", 
    "StubPerkIDs", 
    "absolute_import", 
    "reduce", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.PERKS_XML_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

perks.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.PERK_BONUS_VALUE_PRECISION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.POINT_BLAST_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.PerkIDs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LOADER_INTUITION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.PerkMasks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PERK_ID_MASK", 
    "PERK_LEVEL_MASK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.PerkState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.PerkTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AUTOPERK", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.PerkTags.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.perks_constants.PerkTags"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.StubPerkIDs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMMANDER_TUTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_constants.reduce

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- items.components.perks_constants.PerkIDs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.perks_constants.PerkTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.perks_constants.PerkTags - **DECLARES_METHOD** -> items.components.perks_constants.PerkTags.pack (Runtime class dictionary)
- items.components.perks_constants.PerkState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.perks_constants - **IMPORTS** -> typing (Runtime module namespace reference)
- items.components.perks_constants.StubPerkIDs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.perks_constants.PerkMasks - **INHERITS** -> __builtin__.object (Runtime class __bases__)