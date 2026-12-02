# cgf_components_common.state_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components_common.state_components
- **Objects:** 20
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_components_common.state_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_components_common/state_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "DEATH_REASON", 
    "DeathComponentDescriptor", 
    "HealthComponentDescriptor", 
    "RemoveOnDeathComponent", 
    "SpawnOnDeathComponent", 
    "StateSwitcherComponent", 
    "VehicleHealthObserverComponent", 
    "_DEFAULT_HEALTH", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.ComponentProperty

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

### cgf_components_common.state_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.DEATH_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTROYED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.DeathComponentDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### cgf_components_common.state_components.HealthComponentDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "health", 
    "maxHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components_common.state_components.HealthComponentDescriptor.health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.state_components.HealthComponentDescriptor"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components_common.state_components.HealthComponentDescriptor.maxHealth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.state_components.HealthComponentDescriptor"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Python API and Object Model

### cgf_components_common.state_components.RemoveOnDeathComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "delay", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.SpawnOnDeathComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "attachToGO", 
    "category", 
    "delay", 
    "domain", 
    "editorTitle", 
    "prefabPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.StateSwitcherComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.StateSwitcherComponent.getState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getState(self: GenericComponents.StateSwitcherComponent) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.state_components.StateSwitcherComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.state_components.StateSwitcherComponent.requestState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.state_components.StateSwitcherComponent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### cgf_components_common.state_components.VehicleHealthObserverComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### cgf_components_common.state_components._DEFAULT_HEALTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

300

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### cgf_components_common.state_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components_common.state_components.StateSwitcherComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components_common.state_components.StateSwitcherComponent - **DECLARES_METHOD** -> cgf_components_common.state_components.StateSwitcherComponent.getState (Runtime class dictionary)
- cgf_components_common.state_components.StateSwitcherComponent - **DECLARES_METHOD** -> cgf_components_common.state_components.StateSwitcherComponent.requestState (Runtime class dictionary)
- cgf_components_common.state_components.HealthComponentDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.HealthComponentDescriptor - **DECLARES_METHOD** -> cgf_components_common.state_components.HealthComponentDescriptor.health (Runtime class dictionary)
- cgf_components_common.state_components.HealthComponentDescriptor - **DECLARES_METHOD** -> cgf_components_common.state_components.HealthComponentDescriptor.maxHealth (Runtime class dictionary)
- cgf_components_common.state_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.state_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.state_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.state_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.state_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components_common.state_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.state_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.state_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.state_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.state_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.state_components.SpawnOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.VehicleHealthObserverComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.RemoveOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components_common.state_components.DeathComponentDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.DEATH_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)