# ids_generators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ids_generators
- **Objects:** 10
- **Updated:** 2026-12-02 11:20:00

## Objects

### ids_generators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/ids_generators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Int32IDGenerator", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "time"
  ]
}

### ids_generators.Int32IDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ids_generators.Int32IDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ids_generators.Int32IDGenerator"
}

### ids_generators.Int32IDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ids_generators.Int32IDGenerator"
}

### ids_generators.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ids_generators.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ids_generators.SequenceIDGenerator"
}

### ids_generators.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ids_generators.SequenceIDGenerator"
}

### ids_generators.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ids_generators.SequenceIDGenerator"
}

### ids_generators.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ids_generators.SequenceIDGenerator"
}

### ids_generators.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ids_generators.SequenceIDGenerator"
}

## Relationships

- ids_generators.Int32IDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ids_generators.Int32IDGenerator - **DECLARES_PROPERTY** -> ids_generators.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- ids_generators.Int32IDGenerator - **DECLARES_METHOD** -> ids_generators.Int32IDGenerator.next (Runtime class dictionary)
- ids_generators.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ids_generators.SequenceIDGenerator - **DECLARES_PROPERTY** -> ids_generators.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- ids_generators.SequenceIDGenerator - **DECLARES_METHOD** -> ids_generators.SequenceIDGenerator.max (Runtime class dictionary)
- ids_generators.SequenceIDGenerator - **DECLARES_METHOD** -> ids_generators.SequenceIDGenerator.clear (Runtime class dictionary)
- ids_generators.SequenceIDGenerator - **DECLARES_METHOD** -> ids_generators.SequenceIDGenerator.next (Runtime class dictionary)
- ids_generators.SequenceIDGenerator - **DECLARES_PROPERTY** -> ids_generators.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- ids_generators - **IMPORTS** -> time (Runtime module namespace reference)