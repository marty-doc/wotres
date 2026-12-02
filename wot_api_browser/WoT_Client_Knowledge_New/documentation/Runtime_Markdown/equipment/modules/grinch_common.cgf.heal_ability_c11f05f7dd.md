# grinch_common.cgf.heal_ability

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.cgf.heal_ability
- **Objects:** 14
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.cgf.heal_ability

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/cgf/heal_ability.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "GrinchHealZoneConfigComponent", 
    "GrinchHealZoneTriggerComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent", 
    "typing"
  ]
}

### grinch_common.cgf.heal_ability.ComponentProperty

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

### grinch_common.cgf.heal_ability.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.heal_ability.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.heal_ability.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.heal_ability.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.heal_ability.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "blockers", 
    "category", 
    "domain", 
    "editorTitle", 
    "factorNames", 
    "factorOperations", 
    "factorValues", 
    "getFactors", 
    "healAmount", 
    "ownerID", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Resources and Configuration

### grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent.getFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Resources and Configuration

### grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "addAffectedVehicle", 
    "affectedVehicles", 
    "category", 
    "domain", 
    "editorTitle", 
    "removeAffectedVehicle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.addAffectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.affectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.removeAffectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### grinch_common.cgf.heal_ability.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

## Relationships

- grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent - **DECLARES_METHOD** -> grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.addAffectedVehicle (Runtime class dictionary)
- grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent - **DECLARES_METHOD** -> grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.affectedVehicles (Runtime class dictionary)
- grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent - **DECLARES_METHOD** -> grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.removeAffectedVehicle (Runtime class dictionary)
- grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent - **DECLARES_METHOD** -> grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent.getFactors (Runtime class dictionary)
- grinch_common.cgf.heal_ability - **IMPORTS** -> Triggers (Runtime module namespace reference)
- grinch_common.cgf.heal_ability.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.heal_ability.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.heal_ability.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.heal_ability.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.heal_ability.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.heal_ability.ComponentProperty - **DECLARES_METHOD** -> grinch_common.cgf.heal_ability.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.heal_ability.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.heal_ability.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.heal_ability.ComponentProperty - **DECLARES_PROPERTY** -> grinch_common.cgf.heal_ability.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.heal_ability - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch_common.cgf.heal_ability - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_common.cgf.heal_ability - **IMPORTS** -> BigWorld (Runtime module namespace reference)