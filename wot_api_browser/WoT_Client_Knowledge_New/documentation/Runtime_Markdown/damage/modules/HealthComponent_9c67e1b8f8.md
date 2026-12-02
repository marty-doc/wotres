# HealthComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/HealthComponent
- **Objects:** 10
- **Updated:** 2026-12-02 10:56:54

## Objects

### HealthComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/HealthComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "Event", 
    "HealthComponent", 
    "HealthComponentDescriptor", 
    "ReplicableDynamicScriptComponent", 
    "absolute_import", 
    "registerReplicableComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### HealthComponent.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### HealthComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HealthComponent.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### HealthComponent.HealthComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "health", 
    "maxHealth", 
    "set_health"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "cgf_components_common.state_components.HealthComponentDescriptor"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### HealthComponent.HealthComponent.set_health

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HealthComponent.HealthComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### HealthComponent.HealthComponentDescriptor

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### HealthComponent.HealthComponentDescriptor.health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HealthComponent.HealthComponentDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### HealthComponent.HealthComponentDescriptor.maxHealth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HealthComponent.HealthComponentDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### HealthComponent.ReplicableDynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### HealthComponent.registerReplicableComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- HealthComponent.ReplicableDynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- HealthComponent.HealthComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- HealthComponent.HealthComponent - **INHERITS** -> cgf_components_common.state_components.HealthComponentDescriptor (Runtime class __bases__)
- HealthComponent.HealthComponent - **DECLARES_METHOD** -> HealthComponent.HealthComponent.set_health (Runtime class dictionary)
- HealthComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- HealthComponent.Event - **DECLARES_METHOD** -> HealthComponent.Event.clear (Runtime class dictionary)
- HealthComponent.HealthComponentDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HealthComponent.HealthComponentDescriptor - **DECLARES_METHOD** -> HealthComponent.HealthComponentDescriptor.health (Runtime class dictionary)
- HealthComponent.HealthComponentDescriptor - **DECLARES_METHOD** -> HealthComponent.HealthComponentDescriptor.maxHealth (Runtime class dictionary)