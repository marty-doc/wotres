# cgf_components.on_shot_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.on_shot_components
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:55

## Objects

### cgf_components.on_shot_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/on_shot_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "EffectOnShotComponent", 
    "SoundOnShotComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_shot_components.ComponentProperty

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

### cgf_components.on_shot_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_shot_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_shot_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_shot_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_shot_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_shot_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_shot_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_shot_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_shot_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_shot_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_shot_components.EffectOnShotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectPath", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### cgf_components.on_shot_components.SoundOnShotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "soundPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### cgf_components.on_shot_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.on_shot_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_shot_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_shot_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.on_shot_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_shot_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.on_shot_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.on_shot_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.on_shot_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_shot_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.on_shot_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_shot_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.on_shot_components.SoundOnShotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_shot_components.EffectOnShotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_shot_components - **IMPORTS** -> CGF (Runtime module namespace reference)