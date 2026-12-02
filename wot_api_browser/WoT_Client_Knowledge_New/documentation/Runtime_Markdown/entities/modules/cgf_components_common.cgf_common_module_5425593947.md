# cgf_components_common.cgf_common_module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components_common.cgf_common_module
- **Objects:** 20
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_components_common.cgf_common_module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_components_common/cgf_common_module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CGF", 
    "CommonScriptsModule", 
    "CrestMovingSequenceParamsComponent", 
    "MaterialComponent", 
    "PrefabSpawnerSystem", 
    "RemoveOnDeathComponent", 
    "SpawnOnDeathComponent", 
    "StateSwitcherSystem", 
    "StationaryReloadSequenceParamsComponent", 
    "VehicleDamageLoggerComponent", 
    "VehicleDestroyingComponent", 
    "VehicleHealthObserverComponent", 
    "VehicleSequenceParamsAttachedComponent", 
    "absolute_import", 
    "registerModule"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.cgf_common_module.CommonScriptsModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.cgf_common_module.CrestMovingSequenceParamsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sequence0PosLayer", 
    "sequence1PosLayer", 
    "sequence2PosLayer", 
    "sequence3PosLayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.cgf_common_module.MaterialComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Reactions", 
    "SpawnerActivated", 
    "SpawnerDeactivated", 
    "_onLoaded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.cgf_common_module.PrefabSpawnerSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.cgf_common_module.PrefabSpawnerSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.cgf_common_module.PrefabSpawnerSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.cgf_common_module.PrefabSpawnerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.cgf_common_module.PrefabSpawnerSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.cgf_common_module.RemoveOnDeathComponent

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

### cgf_components_common.cgf_common_module.SpawnOnDeathComponent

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

### cgf_components_common.cgf_common_module.StateSwitcherSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "GradationAccess", 
    "Reactions", 
    "StateAccess", 
    "StateActivated", 
    "StateDeactivated", 
    "_StateSwitcherSystem__onHealthChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.cgf_common_module.StateSwitcherSystem._StateSwitcherSystem__onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, old, health, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.cgf_common_module.StateSwitcherSystem"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.cgf_common_module.StateSwitcherSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.cgf_common_module.StateSwitcherSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.cgf_common_module.StationaryReloadSequenceParamsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sequenceFinishingLayer", 
    "sequencePreparingLayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.cgf_common_module.VehicleDamageLoggerComponent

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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components_common.cgf_common_module.VehicleDestroyingComponent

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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.cgf_common_module.VehicleHealthObserverComponent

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

### cgf_components_common.cgf_common_module.VehicleSequenceParamsAttachedComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.cgf_common_module.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components_common.cgf_common_module.VehicleDamageLoggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components_common.cgf_common_module.RemoveOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.StationaryReloadSequenceParamsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.MaterialComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.VehicleDestroyingComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.VehicleSequenceParamsAttachedComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.SpawnOnDeathComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.StateSwitcherSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components_common.cgf_common_module.StateSwitcherSystem - **DECLARES_METHOD** -> cgf_components_common.cgf_common_module.StateSwitcherSystem.update (Runtime class dictionary)
- cgf_components_common.cgf_common_module.StateSwitcherSystem - **DECLARES_METHOD** -> cgf_components_common.cgf_common_module.StateSwitcherSystem._StateSwitcherSystem__onHealthChanged (Runtime class dictionary)
- cgf_components_common.cgf_common_module.VehicleHealthObserverComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.CrestMovingSequenceParamsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem - **DECLARES_METHOD** -> cgf_components_common.cgf_common_module.PrefabSpawnerSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem - **DECLARES_METHOD** -> cgf_components_common.cgf_common_module.PrefabSpawnerSystem.update (Runtime class dictionary)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem - **DECLARES_METHOD** -> cgf_components_common.cgf_common_module.PrefabSpawnerSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components_common.cgf_common_module.PrefabSpawnerSystem - **DECLARES_METHOD** -> cgf_components_common.cgf_common_module.PrefabSpawnerSystem._onLoaded (Runtime class dictionary)
- cgf_components_common.cgf_common_module.CommonScriptsModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)