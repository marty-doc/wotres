# DeathComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/DeathComponent
- **Objects:** 17
- **Updated:** 2026-12-02 10:56:49

## Objects

### DeathComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DeathComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ChangeModelOnDeathComponent", 
    "DeathComponent", 
    "DeathComponentDescriptor", 
    "DeathComponentSystem", 
    "EffectOnDeathComponent", 
    "GenericComponents", 
    "LOG_DEBUG_DEV", 
    "Math", 
    "RemoveOnDeathComponent", 
    "ReplicableDynamicScriptComponent", 
    "SoundOnDeathComponent", 
    "SpawnOnDeathComponent", 
    "absolute_import", 
    "changeModel", 
    "loadPrefab", 
    "partial", 
    "registerReplicableComponent", 
    "removeGameObject"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### DeathComponent.ChangeModelOnDeathComponent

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

### DeathComponent.DeathComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "cgf_components_common.state_components.DeathComponentDescriptor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### DeathComponent.DeathComponentDescriptor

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

### DeathComponent.DeathComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ChangeModelOnDeathComponentActivated", 
    "ChangeModelOnDeathComponentDeactivated", 
    "EffectOnDeathComponentActivated", 
    "Reactions", 
    "RemoveOnDeathActivated", 
    "SoundOnDeathComponentActivated", 
    "SpawnOnDeathActivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### DeathComponent.DeathComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DeathComponent.DeathComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### DeathComponent.EffectOnDeathComponent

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

### DeathComponent.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### DeathComponent.RemoveOnDeathComponent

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

### DeathComponent.ReplicableDynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

### DeathComponent.SoundOnDeathComponent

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

### DeathComponent.SpawnOnDeathComponent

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

### DeathComponent.changeModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (go, modelPath, spaceID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### DeathComponent.loadPrefab

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabPath, go, tr, loadIntoHierarchy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### DeathComponent.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### DeathComponent.registerReplicableComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### DeathComponent.removeGameObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (go)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- DeathComponent - **IMPORTS** -> CGF (Runtime module namespace reference)
- DeathComponent.DeathComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- DeathComponent.DeathComponentSystem - **DECLARES_METHOD** -> DeathComponent.DeathComponentSystem.update (Runtime class dictionary)
- DeathComponent.SoundOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DeathComponent.ChangeModelOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DeathComponent.DeathComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DeathComponent.DeathComponent - **INHERITS** -> cgf_components_common.state_components.DeathComponentDescriptor (Runtime class __bases__)
- DeathComponent.EffectOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DeathComponent.ReplicableDynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- DeathComponent.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DeathComponent - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- DeathComponent - **IMPORTS** -> Math (Runtime module namespace reference)
- DeathComponent.SpawnOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DeathComponent.RemoveOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DeathComponent.DeathComponentDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DeathComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)