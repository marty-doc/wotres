# cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component
- **Objects:** 9
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_components_common/vehicle_mechanics/stationary_reload_sequence_params_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "StationaryReloadSequenceParamsComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty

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

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.StationaryReloadSequenceParamsComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty - **DECLARES_METHOD** -> cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.StationaryReloadSequenceParamsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component - **IMPORTS** -> CGF (Runtime module namespace reference)