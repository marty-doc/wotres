# cgf_components_common.vehicle_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components_common.vehicle_components
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_components_common.vehicle_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_components_common/vehicle_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "Triggers", 
    "VehicleDamageLoggerComponent", 
    "VehicleDestroyingComponent", 
    "VehicleSequenceParamsAttachedComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_components.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_components.VehicleDamageLoggerComponent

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

### cgf_components_common.vehicle_components.VehicleDestroyingComponent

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

### cgf_components_common.vehicle_components.VehicleSequenceParamsAttachedComponent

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

### cgf_components_common.vehicle_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- cgf_components_common.vehicle_components.VehicleDamageLoggerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_components - **IMPORTS** -> Triggers (Runtime module namespace reference)
- cgf_components_common.vehicle_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.vehicle_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.vehicle_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.vehicle_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.vehicle_components.ComponentProperty - **DECLARES_METHOD** -> cgf_components_common.vehicle_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.vehicle_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.vehicle_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.vehicle_components.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.vehicle_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.vehicle_components.VehicleSequenceParamsAttachedComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_components.VehicleDestroyingComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_components - **IMPORTS** -> CGF (Runtime module namespace reference)