# ShotsReceiver

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ShotsReceiver
- **Objects:** 18
- **Updated:** 2026-12-02 10:57:04

## Objects

### ShotsReceiver

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ShotsReceiver.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "EFFECT_MATERIAL_INDEXES_BY_IDS", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "EffectOnShotComponent", 
    "Event", 
    "MaterialComponent", 
    "Math", 
    "ReplicableDynamicScriptComponent", 
    "ShotReceiverSystem", 
    "ShotsReceiver", 
    "SoundOnShotComponent", 
    "_DIR_UP", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "partial", 
    "registerReplicableComponent"
  ]
}

### ShotsReceiver.EffectOnShotComponent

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

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### ShotsReceiver.Event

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

**Additional Topics:** Events and Handlers

### ShotsReceiver.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShotsReceiver.Event"
}

**Additional Topics:** Events and Handlers

### ShotsReceiver.MaterialComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "kind", 
    "materials"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Graphics and Rendering

### ShotsReceiver.ReplicableDynamicScriptComponent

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

**Additional Topics:** Entities and Components, User Interface

### ShotsReceiver.ShotReceiverSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EffectAccess", 
    "ExplosionAccess", 
    "MaterialAccess", 
    "Reactions", 
    "ShotActivated", 
    "ShotDeactivated", 
    "SoundAccess", 
    "_ShotReceiverSystem__onShot", 
    "_ShotReceiverSystem__processEffect", 
    "_ShotReceiverSystem__processExplosion", 
    "_ShotReceiverSystem__processSound", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__onShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, hitPoint, hitDir, speed, normal, shotID, effectIndex, prefabEffectIndex, shellType, shellCaliber, matKind, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

**Additional Topics:** Platform and System Integration

### ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, shot, effectPath, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

**Additional Topics:** Platform and System Integration, Visual Effects

### ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, shot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

**Additional Topics:** Platform and System Integration, Visual Effects

### ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, shot, soundPath, transform)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

**Additional Topics:** Platform and System Integration, Sound and Audio

### ShotsReceiver.ShotReceiverSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShotsReceiver.ShotReceiverSystem"
}

**Additional Topics:** Platform and System Integration

### ShotsReceiver.ShotsReceiver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "editorTitle", 
    "receiveShot"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### ShotsReceiver.ShotsReceiver.receiveShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint, hitDir, speed, normal, shotID, effectIndex, prefabEffectIndex, shellType, shellCaliber, matKind, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShotsReceiver.ShotsReceiver"
}

### ShotsReceiver.SoundOnShotComponent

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

**Additional Topics:** Sound and Audio, Entities and Components, User Interface

### ShotsReceiver._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### ShotsReceiver.partial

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

### ShotsReceiver.registerReplicableComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- ShotsReceiver - **IMPORTS** -> logging (Runtime module namespace reference)
- ShotsReceiver.ShotsReceiver - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ShotsReceiver.ShotsReceiver - **DECLARES_METHOD** -> ShotsReceiver.ShotsReceiver.receiveShot (Runtime class dictionary)
- ShotsReceiver.EffectOnShotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ShotsReceiver.MaterialComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ShotsReceiver - **IMPORTS** -> CGF (Runtime module namespace reference)
- ShotsReceiver - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- ShotsReceiver.ShotReceiverSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- ShotsReceiver.ShotReceiverSystem - **DECLARES_METHOD** -> ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__onShot (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem - **DECLARES_METHOD** -> ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processExplosion (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem - **DECLARES_METHOD** -> ShotsReceiver.ShotReceiverSystem.update (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem - **DECLARES_METHOD** -> ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processSound (Runtime class dictionary)
- ShotsReceiver.ShotReceiverSystem - **DECLARES_METHOD** -> ShotsReceiver.ShotReceiverSystem._ShotReceiverSystem__processEffect (Runtime class dictionary)
- ShotsReceiver - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- ShotsReceiver.SoundOnShotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ShotsReceiver.ReplicableDynamicScriptComponent - **INHERITS** -> __builtin__.PyDynamicComponent (Runtime class __bases__)
- ShotsReceiver.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ShotsReceiver - **IMPORTS** -> Math (Runtime module namespace reference)
- ShotsReceiver.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- ShotsReceiver.Event - **DECLARES_METHOD** -> ShotsReceiver.Event.clear (Runtime class dictionary)