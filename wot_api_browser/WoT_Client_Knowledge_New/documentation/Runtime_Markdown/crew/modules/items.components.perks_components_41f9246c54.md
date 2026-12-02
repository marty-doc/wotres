# items.components.perks_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.components.perks_components
- **Objects:** 24
- **Updated:** 2026-12-02 11:20:09

## Objects

### items.components.perks_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/perks_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "Perk", 
    "PerkArgument", 
    "PerkMasks", 
    "PerkTags", 
    "PerksCashe", 
    "SoftException", 
    "absolute_import", 
    "convertPerksDictToList", 
    "convertPerksListToDict", 
    "namedtuple", 
    "packPerk", 
    "reduce", 
    "typing", 
    "unpackPerk", 
    "viewitems", 
    "xrange"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.Perk

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "defaultBlockSettings", 
    "flags", 
    "getArgBonusByLevel", 
    "id", 
    "isAutoperk"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.Perk.getArgBonusByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argName, perkLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.perks_components.Perk"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.Perk.isAutoperk

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.perks_components.Perk"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerkArgument

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PerkArgument(value, postValues)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "postValues", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerkArgument._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.perks_components.PerkArgument"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerkArgument._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PerkArgument object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.perks_components.PerkArgument"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerkArgument._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PerkArgument object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.perks_components.PerkArgument"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerkArgument.postValues

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.perks_components.PerkArgument"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerkArgument.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.perks_components.PerkArgument"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerkMasks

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

### items.components.perks_components.PerkTags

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

### items.components.perks_components.PerkTags.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.perks_components.PerkTags"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerksCashe

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "validatePerk"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.PerksCashe.validatePerk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, perkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.perks_components.PerksCashe"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### items.components.perks_components.SoftException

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### items.components.perks_components.convertPerksDictToList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (perksDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.convertPerksListToDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (perksList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.packPerk

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (perkID, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.reduce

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

### items.components.perks_components.unpackPerk

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.perks_components.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### items.components.perks_components.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- items.components.perks_components.PerkTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.perks_components.PerkTags - **DECLARES_METHOD** -> items.components.perks_components.PerkTags.pack (Runtime class dictionary)
- items.components.perks_components.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.perks_components.PerkArgument - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.perks_components.PerkArgument - **DECLARES_METHOD** -> items.components.perks_components.PerkArgument._make (Runtime class dictionary)
- items.components.perks_components.PerkArgument - **DECLARES_PROPERTY** -> items.components.perks_components.PerkArgument.postValues (Runtime property descriptor)
- items.components.perks_components.PerkArgument - **DECLARES_PROPERTY** -> items.components.perks_components.PerkArgument.value (Runtime property descriptor)
- items.components.perks_components.PerkArgument - **DECLARES_METHOD** -> items.components.perks_components.PerkArgument._replace (Runtime class dictionary)
- items.components.perks_components.PerkArgument - **DECLARES_METHOD** -> items.components.perks_components.PerkArgument._asdict (Runtime class dictionary)
- items.components.perks_components.PerkMasks - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.perks_components.Perk - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.perks_components.Perk - **DECLARES_METHOD** -> items.components.perks_components.Perk.getArgBonusByLevel (Runtime class dictionary)
- items.components.perks_components.Perk - **DECLARES_PROPERTY** -> items.components.perks_components.Perk.isAutoperk (Runtime property descriptor)
- items.components.perks_components - **IMPORTS** -> typing (Runtime module namespace reference)
- items.components.perks_components.PerksCashe - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.components.perks_components.PerksCashe - **DECLARES_METHOD** -> items.components.perks_components.PerksCashe.validatePerk (Runtime class dictionary)
- items.components.perks_components.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)