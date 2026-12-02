# holiday_ops_common.items.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops_common.items.components
- **Objects:** 18
- **Updated:** 2026-12-02 11:19:58

## Objects

### holiday_ops_common.items.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/items/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "SlotDescriptor", 
    "ToyModelOverride", 
    "ToyTransformation", 
    "VariadicDiscountDescriptor", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops_common.items.components.SlotDescriptor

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

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.items.components.ToyModelOverride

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops_common.items.components.ToyModelOverride.createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.components.ToyModelOverride"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops_common.items.components.ToyModelOverride.getUpdateDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.components.ToyModelOverride"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops_common.items.components.ToyTransformation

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops_common.items.components.ToyTransformation._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.components.ToyTransformation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops_common.items.components.ToyTransformation._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ToyTransformation object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.components.ToyTransformation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops_common.items.components.ToyTransformation._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ToyTransformation object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.components.ToyTransformation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops_common.items.components.ToyTransformation.modelOverride

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.ToyTransformation"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### holiday_ops_common.items.components.ToyTransformation.transform

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.ToyTransformation"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops_common.items.components.VariadicDiscountDescriptor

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

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.items.components.VariadicDiscountDescriptor.discountId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.items.components.VariadicDiscountDescriptor.firstGoodieId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Store and Purchases

### holiday_ops_common.items.components.VariadicDiscountDescriptor.goodiesRange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Store and Purchases

### holiday_ops_common.items.components.VariadicDiscountDescriptor.lastGoodieId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Store and Purchases

### holiday_ops_common.items.components.VariadicDiscountDescriptor.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops_common.items.components.VariadicDiscountDescriptor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### holiday_ops_common.items.components.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- holiday_ops_common.items.components.ToyTransformation - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops_common.items.components.ToyTransformation - **DECLARES_METHOD** -> holiday_ops_common.items.components.ToyTransformation._make (Runtime class dictionary)
- holiday_ops_common.items.components.ToyTransformation - **DECLARES_PROPERTY** -> holiday_ops_common.items.components.ToyTransformation.modelOverride (Runtime property descriptor)
- holiday_ops_common.items.components.ToyTransformation - **DECLARES_PROPERTY** -> holiday_ops_common.items.components.ToyTransformation.transform (Runtime property descriptor)
- holiday_ops_common.items.components.ToyTransformation - **DECLARES_METHOD** -> holiday_ops_common.items.components.ToyTransformation._replace (Runtime class dictionary)
- holiday_ops_common.items.components.ToyTransformation - **DECLARES_METHOD** -> holiday_ops_common.items.components.ToyTransformation._asdict (Runtime class dictionary)
- holiday_ops_common.items.components.VariadicDiscountDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.components.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.items.components.VariadicDiscountDescriptor.lastGoodieId (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.items.components.VariadicDiscountDescriptor.level (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.items.components.VariadicDiscountDescriptor.discountId (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.items.components.VariadicDiscountDescriptor.firstGoodieId (Runtime property descriptor)
- holiday_ops_common.items.components.VariadicDiscountDescriptor - **DECLARES_PROPERTY** -> holiday_ops_common.items.components.VariadicDiscountDescriptor.goodiesRange (Runtime property descriptor)
- holiday_ops_common.items.components.SlotDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.components.ToyModelOverride - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.components.ToyModelOverride - **DECLARES_METHOD** -> holiday_ops_common.items.components.ToyModelOverride.createModel (Runtime class dictionary)
- holiday_ops_common.items.components.ToyModelOverride - **DECLARES_METHOD** -> holiday_ops_common.items.components.ToyModelOverride.getUpdateDict (Runtime class dictionary)