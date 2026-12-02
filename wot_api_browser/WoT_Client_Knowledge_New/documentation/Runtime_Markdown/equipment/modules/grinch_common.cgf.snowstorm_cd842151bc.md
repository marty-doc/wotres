# grinch_common.cgf.snowstorm

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.cgf.snowstorm
- **Objects:** 10
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.snowstorm

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/snowstorm.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GrinchSnowstormTarget", 
    "GrinchSnowstormTriggerComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.snowstorm.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.snowstorm.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.snowstorm.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.snowstorm.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.snowstorm.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.snowstorm.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.snowstorm.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.snowstorm.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.snowstorm.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.snowstorm.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.snowstorm.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.snowstorm.GrinchSnowstormTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.snowstorm.GrinchSnowstormTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.snowstorm.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch_common.cgf.snowstorm - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch_common.cgf.snowstorm.GrinchSnowstormTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.snowstorm.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.snowstorm.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.snowstorm.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.snowstorm.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.snowstorm.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.snowstorm.ComponentProperty - **DECLARES_METHOD** -> grinch_common.cgf.snowstorm.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.snowstorm.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.snowstorm.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.snowstorm.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.snowstorm.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.snowstorm - **IMPORTS** -> Triggers (Runtime module namespace reference)
- grinch_common.cgf.snowstorm.GrinchSnowstormTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)