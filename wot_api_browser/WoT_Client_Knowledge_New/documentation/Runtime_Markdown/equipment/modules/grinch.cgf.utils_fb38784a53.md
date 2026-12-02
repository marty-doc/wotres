# grinch.cgf.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.utils
- **Objects:** 12
- **Updated:** 2026-12-02 11:00:14

## Objects

### grinch.cgf.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "BigWorld", 
    "CGF", 
    "EntityGOSync", 
    "IS_CLIENT", 
    "_grinchPredicate", 
    "absolute_import", 
    "bonusCapsPredicate", 
    "dependency", 
    "getCmpByTypeInTopMostParent", 
    "getDerivedUUID", 
    "getVehicleFromGO", 
    "makeComponentOnParamsPredicate", 
    "zlib"
  ]
}

### grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### grinch.cgf.utils.EntityGOSync

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components

### grinch.cgf.utils.EntityGOSync.entity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.utils.EntityGOSync"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components

### grinch.cgf.utils.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### grinch.cgf.utils._grinchPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.cgf.utils.bonusCapsPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (caps, spaceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.cgf.utils.getCmpByTypeInTopMostParent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, gameObject, clazz)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.cgf.utils.getDerivedUUID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (baseUUID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.cgf.utils.getVehicleFromGO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### grinch.cgf.utils.makeComponentOnParamsPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusCap, disabledPerformanceGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch.cgf.utils - **IMPORTS** -> zlib (Runtime module namespace reference)
- grinch.cgf.utils - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> grinch.cgf.utils.ARENA_BONUS_TYPE_CAPS._const_type (Runtime class dictionary)
- grinch.cgf.utils.EntityGOSync - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- grinch.cgf.utils.EntityGOSync - **DECLARES_PROPERTY** -> grinch.cgf.utils.EntityGOSync.entity (Runtime property descriptor)
- grinch.cgf.utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)