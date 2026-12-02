# battle_results_shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_results_shared
- **Objects:** 19
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_results_shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_results_shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AVATAR_PRIVATE_STATS", 
    "AVATAR_PRIVATE_STATS_INDICES", 
    "PREMIUM_TYPE", 
    "PREM_BONUS_TYPES", 
    "UNIT_CLAN_MEMBERSHIP", 
    "VEH_INTERACTION_DETAILS", 
    "VEH_INTERACTION_DETAILS_INDICES", 
    "VEH_INTERACTION_DETAILS_INIT_VALUES", 
    "VEH_INTERACTION_DETAILS_LAYOUT", 
    "VEH_INTERACTION_DETAILS_MAX_VALUES", 
    "VEH_INTERACTION_DETAILS_NAMES", 
    "VEH_INTERACTION_DETAILS_TYPES", 
    "VEH_INTERACTIVE_STATS", 
    "VEH_INTERACTIVE_STATS_INDICES", 
    "VehicleInteractionDetails", 
    "_PREM_TYPE_TO_FACTOR100_NAMES", 
    "_VehicleInteractionDetailsItem", 
    "absolute_import", 
    "dictToList", 
    "listToDict", 
    "struct", 
    "viewitems", 
    "x", 
    "xrange", 
    "zip"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results_shared.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_results_shared.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results_shared.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_results_shared.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results_shared.PREMIUM_TYPE"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### battle_results_shared.PREM_BONUS_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CREDITS", 
    "DYN_CURRENCIES", 
    "TMEN_XP", 
    "XP"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battle_results_shared.UNIT_CLAN_MEMBERSHIP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY", 
    "NONE", 
    "SAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### battle_results_shared.VEH_INTERACTION_DETAILS_LAYOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BbHHHHHIHHHHHIHHfIHHHBHI

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_results_shared.VehicleInteractionDetails

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fromPacked", 
    "pack", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_results_shared.VehicleInteractionDetails.fromPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results_shared.VehicleInteractionDetails"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_results_shared.VehicleInteractionDetails.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results_shared.VehicleInteractionDetails"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_results_shared.VehicleInteractionDetails.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results_shared.VehicleInteractionDetails"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_results_shared._VehicleInteractionDetailsItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleInteractionDetailsItem__fmt2py"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_results_shared._VehicleInteractionDetailsItem._VehicleInteractionDetailsItem__fmt2py

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (format)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results_shared._VehicleInteractionDetailsItem"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_results_shared.dictToList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (indices, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_results_shared.listToDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (names, l)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_results_shared.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_results_shared.xrange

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

**Additional Topics:** Equipment and Consumables

### battle_results_shared.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results_shared.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_results_shared.zip"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battle_results_shared.UNIT_CLAN_MEMBERSHIP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results_shared.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results_shared.VehicleInteractionDetails - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results_shared.VehicleInteractionDetails - **DECLARES_METHOD** -> battle_results_shared.VehicleInteractionDetails.fromPacked (Runtime class dictionary)
- battle_results_shared.VehicleInteractionDetails - **DECLARES_METHOD** -> battle_results_shared.VehicleInteractionDetails.toDict (Runtime class dictionary)
- battle_results_shared.VehicleInteractionDetails - **DECLARES_METHOD** -> battle_results_shared.VehicleInteractionDetails.pack (Runtime class dictionary)
- battle_results_shared - **IMPORTS** -> struct (Runtime module namespace reference)
- battle_results_shared.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results_shared.zip - **DECLARES_METHOD** -> battle_results_shared.zip.next (Runtime class dictionary)
- battle_results_shared.PREMIUM_TYPE - **DECLARES_METHOD** -> battle_results_shared.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- battle_results_shared.PREMIUM_TYPE - **DECLARES_METHOD** -> battle_results_shared.PREMIUM_TYPE.initialData (Runtime class dictionary)
- battle_results_shared._VehicleInteractionDetailsItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_results_shared._VehicleInteractionDetailsItem - **DECLARES_METHOD** -> battle_results_shared._VehicleInteractionDetailsItem._VehicleInteractionDetailsItem__fmt2py (Runtime class dictionary)