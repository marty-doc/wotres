# items.crew_junk_convert_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.crew_junk_convert_helper
- **Objects:** 16
- **Updated:** 2026-12-02 11:20:12

## Objects

### items.crew_junk_convert_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/crew_junk_convert_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BROCHURE_XP", 
    "CREW_BOOK_XP", 
    "GUIDE_XP", 
    "NATIONS_CREW_BOOKS", 
    "VALID_GROUP", 
    "XP_TRASH_LIMIT", 
    "_savingTrashTankmanXP", 
    "absolute_import", 
    "calculateXpFromTankmen", 
    "checkFreeSkills", 
    "checkUnique", 
    "checkXPLimit", 
    "defaultdict", 
    "findJunkTankmen", 
    "getNationBooksFromXp", 
    "isTrashTankman", 
    "tankmen", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.BROCHURE_XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.CREW_BOOK_XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

250001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.GUIDE_XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.XP_TRASH_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

210060

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper._savingTrashTankmanXP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanDescr, cashVehicleNativeType, savingXPByNation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.crew_junk_convert_helper.calculateXpFromTankmen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmenCompDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.crew_junk_convert_helper.checkFreeSkills

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.checkUnique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.checkXPLimit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### items.crew_junk_convert_helper.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.crew_junk_convert_helper.defaultdict"
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.findJunkTankmen

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.crew_junk_convert_helper.getNationBooksFromXp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xpByNation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.crew_junk_convert_helper.isTrashTankman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.crew_junk_convert_helper.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- items.crew_junk_convert_helper.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.crew_junk_convert_helper.defaultdict - **DECLARES_METHOD** -> items.crew_junk_convert_helper.defaultdict.copy (Runtime class dictionary)
- items.crew_junk_convert_helper - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- items.crew_junk_convert_helper - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.crew_junk_convert_helper - **IMPORTS** -> typing (Runtime module namespace reference)