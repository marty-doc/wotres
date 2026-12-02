# cgf_components_common.sequence_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components_common.sequence_components
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_components_common.sequence_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_components_common/sequence_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "OnAppearPrefabSpawnComponent", 
    "OnDisappearPrefabSpawnComponent", 
    "PrefabSpawnerSystem", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.ComponentProperty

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

### cgf_components_common.sequence_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.sequence_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.OnAppearPrefabSpawnComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "prefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.OnDisappearPrefabSpawnComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "prefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.PrefabSpawnerSystem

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

### cgf_components_common.sequence_components.PrefabSpawnerSystem._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.sequence_components.PrefabSpawnerSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.sequence_components.PrefabSpawnerSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.sequence_components.PrefabSpawnerSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.sequence_components.PrefabSpawnerSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.sequence_components.PrefabSpawnerSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.sequence_components.PrefabSpawnerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.sequence_components.PrefabSpawnerSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components_common.sequence_components.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components_common.sequence_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components_common.sequence_components.OnAppearPrefabSpawnComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.sequence_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.sequence_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.sequence_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.sequence_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.sequence_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.sequence_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components_common.sequence_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.sequence_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.sequence_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.sequence_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.sequence_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.sequence_components.PrefabSpawnerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components_common.sequence_components.PrefabSpawnerSystem - **DECLARES_METHOD** -> cgf_components_common.sequence_components.PrefabSpawnerSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components_common.sequence_components.PrefabSpawnerSystem - **DECLARES_METHOD** -> cgf_components_common.sequence_components.PrefabSpawnerSystem.update (Runtime class dictionary)
- cgf_components_common.sequence_components.PrefabSpawnerSystem - **DECLARES_METHOD** -> cgf_components_common.sequence_components.PrefabSpawnerSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components_common.sequence_components.PrefabSpawnerSystem - **DECLARES_METHOD** -> cgf_components_common.sequence_components.PrefabSpawnerSystem._onLoaded (Runtime class dictionary)
- cgf_components_common.sequence_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components_common.sequence_components.OnDisappearPrefabSpawnComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)