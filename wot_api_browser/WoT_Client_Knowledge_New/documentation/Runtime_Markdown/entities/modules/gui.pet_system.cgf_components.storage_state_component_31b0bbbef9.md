# gui.pet_system.cgf_components.storage_state_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.pet_system.cgf_components.storage_state_component
- **Objects:** 10
- **Updated:** 2026-12-02 11:14:49

## Objects

### gui.pet_system.cgf_components.storage_state_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/pet_system/cgf_components/storage_state_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "StorageStateComponent", 
    "StorageStateKey", 
    "registerComponent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty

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

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.StorageStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "names", 
    "storageObjectKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.StorageStateKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "LOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.pet_system.cgf_components.storage_state_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.pet_system.cgf_components.storage_state_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.storage_state_component.ComponentProperty.index (Runtime property descriptor)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.storage_state_component.ComponentProperty.name (Runtime property descriptor)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty - **DECLARES_METHOD** -> gui.pet_system.cgf_components.storage_state_component.ComponentProperty.applyIndex (Runtime class dictionary)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.storage_state_component.ComponentProperty.ownerName (Runtime property descriptor)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty - **DECLARES_PROPERTY** -> gui.pet_system.cgf_components.storage_state_component.ComponentProperty.metadata (Runtime property descriptor)
- gui.pet_system.cgf_components.storage_state_component.StorageStateKey - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.storage_state_component.StorageStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.storage_state_component - **IMPORTS** -> CGF (Runtime module namespace reference)