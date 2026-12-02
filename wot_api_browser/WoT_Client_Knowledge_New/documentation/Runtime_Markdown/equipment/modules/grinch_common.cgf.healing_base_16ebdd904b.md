# grinch_common.cgf.healing_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.cgf.healing_base
- **Objects:** 10
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.healing_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/healing_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GrinchHealingBaseComponent", 
    "IsAtHealBaseComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.healing_base.ComponentProperty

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

### grinch_common.cgf.healing_base.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.healing_base.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.healing_base.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.healing_base.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.healing_base.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.healing_base.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.healing_base.GrinchHealingBaseComponent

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

### grinch_common.cgf.healing_base.IsAtHealBaseComponent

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

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.healing_base.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch_common.cgf.healing_base - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch_common.cgf.healing_base.GrinchHealingBaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.healing_base.IsAtHealBaseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.healing_base.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.healing_base.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.healing_base.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.healing_base.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.healing_base.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.healing_base.ComponentProperty - **DECLARES_METHOD** -> grinch_common.cgf.healing_base.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.healing_base.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.healing_base.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.healing_base.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.healing_base.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.healing_base - **IMPORTS** -> Triggers (Runtime module namespace reference)