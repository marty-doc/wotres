# cgf_components.on_death_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.on_death_components
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.on_death_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/on_death_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CGF", 
    "ChangeModelOnDeathComponent", 
    "ComponentProperty", 
    "EffectOnDeathComponent", 
    "SoundOnDeathComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_death_components.ChangeModelOnDeathComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "delay", 
    "domain", 
    "editorTitle", 
    "group", 
    "modelPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### cgf_components.on_death_components.ComponentProperty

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

### cgf_components.on_death_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_death_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_death_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_death_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_death_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.on_death_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.on_death_components.EffectOnDeathComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "attachToGO", 
    "delay", 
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

### cgf_components.on_death_components.SoundOnDeathComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "attachToGO", 
    "delay", 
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

### cgf_components.on_death_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.on_death_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.on_death_components.SoundOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_death_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_death_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_death_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.on_death_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_death_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.on_death_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components.on_death_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.on_death_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_death_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.on_death_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.on_death_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.on_death_components.ChangeModelOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.on_death_components.EffectOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)