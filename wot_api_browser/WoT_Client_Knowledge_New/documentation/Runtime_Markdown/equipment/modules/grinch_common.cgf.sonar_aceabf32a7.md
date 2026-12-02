# grinch_common.cgf.sonar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.cgf.sonar
- **Objects:** 12
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.sonar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/sonar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GrinchChainedActivationComponent", 
    "GrinchChainedActivationControllerComponent", 
    "GrinchSonarComponent", 
    "GrinchSonarTriggerComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.sonar.ComponentProperty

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

### grinch_common.cgf.sonar.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.sonar.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.sonar.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.sonar.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.sonar.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.sonar.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.sonar.GrinchChainedActivationComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "order"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.sonar.GrinchChainedActivationControllerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "duration", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.sonar.GrinchSonarComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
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

### grinch_common.cgf.sonar.GrinchSonarTriggerComponent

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

### grinch_common.cgf.sonar.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch_common.cgf.sonar - **IMPORTS** -> Triggers (Runtime module namespace reference)
- grinch_common.cgf.sonar.GrinchSonarComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.sonar.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.sonar.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.sonar.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.sonar.ComponentProperty - **DECLARES_METHOD** -> grinch_common.cgf.sonar.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.sonar.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.sonar.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.sonar.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.sonar.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.sonar.GrinchChainedActivationComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar.GrinchChainedActivationControllerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.sonar - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch_common.cgf.sonar.GrinchSonarTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)