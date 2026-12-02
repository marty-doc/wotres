# gui.shared.crits_mask_parser

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.crits_mask_parser
- **Objects:** 23
- **Updated:** 2026-12-02 11:16:25

## Objects

### gui.shared.crits_mask_parser

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/crits_mask_parser.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BitmaskHelper", 
    "CONST_CONTAINER", 
    "CRIT_MASK_SUB_TYPES", 
    "VEHICLE_DEVICE_TYPE_NAMES", 
    "VEHICLE_TANKMAN_TYPE_NAMES", 
    "absolute_import", 
    "critsParserGenerator", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.crits_mask_parser.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.CRIT_MASK_SUB_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CRITICAL_DEVICES", 
    "DESTROYED_DEVICES", 
    "DESTROYED_TANKMENS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.critsParserGenerator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.crits_mask_parser.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.crits_mask_parser.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.crits_mask_parser.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.crits_mask_parser.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.crits_mask_parser.CRIT_MASK_SUB_TYPES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.crits_mask_parser.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.remove (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.add (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.shared.crits_mask_parser.BitmaskHelper - **DECLARES_METHOD** -> gui.shared.crits_mask_parser.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)