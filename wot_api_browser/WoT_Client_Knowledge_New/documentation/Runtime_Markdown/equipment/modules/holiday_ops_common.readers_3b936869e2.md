# holiday_ops_common.readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.readers
- **Objects:** 35
- **Updated:** 2026-12-02 11:19:59

## Objects

### holiday_ops_common.readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "Any", 
    "DEFAULT_OBJECT_UNLOCK_LEVEL", 
    "Dict", 
    "HOSoftException", 
    "List", 
    "OBJECT_MAX_LEVEL", 
    "OBJECT_MIN_LEVEL", 
    "Optional", 
    "ResMgr", 
    "SlotDescriptor", 
    "TOY_TYPES", 
    "ToyModelOverride", 
    "ToyTransformation", 
    "VariadicDiscountDescriptor", 
    "_readSlotSection", 
    "_readToyTransformationNode", 
    "_readToyTransformationsSection", 
    "_readVariadicDiscount", 
    "absolute_import", 
    "buildVariadicDiscountsCache", 
    "contextlib", 
    "intern", 
    "openSection", 
    "readSlots"
  ]
}

### holiday_ops_common.readers.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.readers.DEFAULT_OBJECT_UNLOCK_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.readers.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### holiday_ops_common.readers.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.readers.Dict"
}

### holiday_ops_common.readers.HOSoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.readers.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### holiday_ops_common.readers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.readers.List"
}

### holiday_ops_common.readers.OBJECT_MAX_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.readers.OBJECT_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.readers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.readers.SlotDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### holiday_ops_common.readers.ToyModelOverride

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FIELDS_MAP", 
    "_FLOAT_PARAMS", 
    "animationSequence", 
    "createModel", 
    "getUpdateDict", 
    "hangingAnimationSequence", 
    "hangingEffectName", 
    "maxAlphaDistance", 
    "minAlpha", 
    "modelOverride", 
    "regularEffectName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops_common.readers.ToyModelOverride.createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.readers.ToyModelOverride"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops_common.readers.ToyModelOverride.getUpdateDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.readers.ToyModelOverride"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops_common.readers.ToyTransformation

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ToyTransformation(transform, modelOverride)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modelOverride", 
    "transform"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops_common.readers.ToyTransformation._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.ToyTransformation._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ToyTransformation object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.ToyTransformation._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ToyTransformation object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.ToyTransformation.modelOverride

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

**Additional Topics:** Battle Modes and Scenarios

### holiday_ops_common.readers.ToyTransformation.transform

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.ToyTransformation"
}

### holiday_ops_common.readers.VariadicDiscountDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_firstGoodieId", 
    "_id", 
    "_lastGoodieId", 
    "_level", 
    "discountId", 
    "firstGoodieId", 
    "goodiesRange", 
    "lastGoodieId", 
    "level"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### holiday_ops_common.readers.VariadicDiscountDescriptor.discountId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### holiday_ops_common.readers.VariadicDiscountDescriptor.firstGoodieId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

**Additional Topics:** Python API and Object Model, Store and Purchases, XML and Game Configuration

### holiday_ops_common.readers.VariadicDiscountDescriptor.goodiesRange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

**Additional Topics:** Python API and Object Model, Store and Purchases, XML and Game Configuration

### holiday_ops_common.readers.VariadicDiscountDescriptor.lastGoodieId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

**Additional Topics:** Python API and Object Model, Store and Purchases, XML and Game Configuration

### holiday_ops_common.readers.VariadicDiscountDescriptor.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.readers.VariadicDiscountDescriptor"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### holiday_ops_common.readers._readSlotSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops_common.readers._readToyTransformationNode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (node)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### holiday_ops_common.readers._readToyTransformationsSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### holiday_ops_common.readers._readVariadicDiscount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.readers.buildVariadicDiscountsCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.readers.intern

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

**Additional Topics:** Vehicle Physics and Movement

### holiday_ops_common.readers.openSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.readers.readSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- holiday_ops_common.readers.ToyTransformation - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops_common.readers.ToyTransformation - **DECLARES_METHOD** -> holiday_ops_common.readers.ToyTransformation._make (Runtime class dictionary)
- holiday_ops_common.readers.ToyTransformation - **DECLARES_PROPERTY** -> holiday_ops_common.readers.ToyTransformation.modelOverride (Runtime property descriptor)
- holiday_ops_common.readers.ToyTransformation - **DECLARES_PROPERTY** -> holiday_ops_common.readers.ToyTransformation.transform (Runtime property descriptor)
- holiday_ops_common.readers.ToyTransformation - **DECLARES_METHOD** -> holiday_ops_common.readers.ToyTransformation._replace (Runtime class dictionary)
- holiday_ops_common.readers.ToyTransformation - **DECLARES_METHOD** -> holiday_ops_common.readers.ToyTransformation._asdict (Runtime class dictionary)
- holiday_ops_common.readers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops_common.readers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.readers.List - **DECLARES_METHOD** -> holiday_ops_common.readers.List._gorg (Runtime class dictionary)
- holiday_ops_common.readers.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.readers.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.readers.Dict - **DECLARES_METHOD** -> holiday_ops_common.readers.Dict._gorg (Runtime class dictionary)
- holiday_ops_common.readers.ToyModelOverride - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.readers.ToyModelOverride - **DECLARES_METHOD** -> holiday_ops_common.readers.ToyModelOverride.createModel (Runtime class dictionary)
- holiday_ops_common.readers.ToyModelOverride - **DECLARES_METHOD** -> holiday_ops_common.readers.ToyModelOverride.getUpdateDict (Runtime class dictionary)
- holiday_ops_common.readers.HOSoftException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- holiday_ops_common.readers.SlotDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.readers.VariadicDiscountDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.readers.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.readers.VariadicDiscountDescriptor.lastGoodieId (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.readers.VariadicDiscountDescriptor.level (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.readers.VariadicDiscountDescriptor.discountId (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.readers.VariadicDiscountDescriptor.firstGoodieId (Runtime property descriptor)
- holiday_ops_common.readers.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.readers.VariadicDiscountDescriptor.goodiesRange (Runtime property descriptor)
- holiday_ops_common.readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- holiday_ops_common.readers - **IMPORTS** -> contextlib (Runtime module namespace reference)