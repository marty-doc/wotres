# grinch_common.cgf.common_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/grinch_common.cgf.common_components
- **Objects:** 13
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.common_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/common_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GrinchTeamComponent", 
    "GrinchVulnerabilityConfigComponent", 
    "OnLinkedDisappearPrefabSpawner", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.common_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.GrinchTeamComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.GrinchVulnerabilityConfigComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "activationDelay", 
    "blockers", 
    "category", 
    "debuffDuration", 
    "domain", 
    "editorTitle", 
    "ownerId", 
    "receivedDamageFactor", 
    "startingDamage", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "linkedComponent", 
    "prefab", 
    "useTransform"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner.prefab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner.useTransform

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch_common.cgf.common_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- grinch_common.cgf.common_components.GrinchVulnerabilityConfigComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner - **DECLARES_METHOD** -> grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner.prefab (Runtime class dictionary)
- grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner - **DECLARES_METHOD** -> grinch_common.cgf.common_components.OnLinkedDisappearPrefabSpawner.useTransform (Runtime class dictionary)
- grinch_common.cgf.common_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.common_components.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.common_components.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.common_components.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.common_components.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.common_components.ComponentProperty - **DECLARES_METHOD** -> grinch_common.cgf.common_components.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.common_components.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.common_components.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.common_components.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.common_components.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.common_components.GrinchTeamComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.common_components - **IMPORTS** -> CGF (Runtime module namespace reference)