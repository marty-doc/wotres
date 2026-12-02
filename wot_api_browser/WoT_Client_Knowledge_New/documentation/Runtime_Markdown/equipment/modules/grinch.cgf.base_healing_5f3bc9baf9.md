# grinch.cgf.base_healing

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.cgf.base_healing
- **Objects:** 17
- **Updated:** 2026-12-02 11:00:08

## Objects

### grinch.cgf.base_healing

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/base_healing.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "GenericComponents", 
    "GrinchBaseHealingComponent", 
    "GrinchBaseHealingSystem", 
    "_logger", 
    "absolute_import", 
    "getVehicleFromGO", 
    "logging", 
    "registerComponent", 
    "typing"
  ]
}

### grinch.cgf.base_healing.ComponentProperty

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

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.base_healing.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.base_healing.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.base_healing.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.base_healing.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.base_healing.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.base_healing.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.base_healing.GrinchBaseHealingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "animator", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### grinch.cgf.base_healing.GrinchBaseHealingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AnimatorAccess", 
    "HealingAccess", 
    "HealingActivated", 
    "HealingRemoved", 
    "Reactions", 
    "_onHealthChanged", 
    "_updateVisual", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.base_healing.GrinchBaseHealingSystem._onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, attackerID, deltaHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

**Additional Topics:** Damage and Destruction, Platform and System Integration

### grinch.cgf.base_healing.GrinchBaseHealingSystem._updateVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, healComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.base_healing.GrinchBaseHealingSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.base_healing.GrinchBaseHealingSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.base_healing.GrinchBaseHealingSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.base_healing.GrinchBaseHealingSystem"
}

**Additional Topics:** Platform and System Integration

### grinch.cgf.base_healing._logger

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

### grinch.cgf.base_healing.getVehicleFromGO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### grinch.cgf.base_healing.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch.cgf.base_healing - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.cgf.base_healing.GrinchBaseHealingSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.base_healing.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.base_healing.GrinchBaseHealingSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.base_healing.GrinchBaseHealingSystem.update (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.base_healing.GrinchBaseHealingSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.base_healing.GrinchBaseHealingSystem._updateVisual (Runtime class dictionary)
- grinch.cgf.base_healing.GrinchBaseHealingSystem - **DECLARES_METHOD** -> grinch.cgf.base_healing.GrinchBaseHealingSystem._onHealthChanged (Runtime class dictionary)
- grinch.cgf.base_healing.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.base_healing.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.base_healing.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.base_healing.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.base_healing.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.base_healing.ComponentProperty - **DECLARES_METHOD** -> grinch.cgf.base_healing.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.base_healing.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.base_healing.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.base_healing.ComponentProperty - **DECLARES_PROPERTY** -> grinch.cgf.base_healing.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.base_healing.GrinchBaseHealingComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.base_healing - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.base_healing - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.base_healing - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.cgf.base_healing - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- grinch.cgf.base_healing - **IMPORTS** -> BigWorld (Runtime module namespace reference)