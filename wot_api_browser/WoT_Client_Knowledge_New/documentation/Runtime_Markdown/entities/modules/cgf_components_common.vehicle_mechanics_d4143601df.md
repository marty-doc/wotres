# cgf_components_common.vehicle_mechanics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components_common.vehicle_mechanics
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_components_common.vehicle_mechanics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/cgf_components_common/vehicle_mechanics/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CrestMovingSequenceParamsComponent", 
    "StationaryReloadSequenceParamsComponent", 
    "absolute_import", 
    "crest_moving_sequence_params_component", 
    "staged_jet_boosters", 
    "stationary_reload_sequence_params_component"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.CrestMovingSequenceParamsComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components_common.vehicle_mechanics.StationaryReloadSequenceParamsComponent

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

## Relationships

- cgf_components_common.vehicle_mechanics - **IMPORTS** -> cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component (Runtime module namespace reference)
- cgf_components_common.vehicle_mechanics.StationaryReloadSequenceParamsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics.CrestMovingSequenceParamsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics - **IMPORTS** -> cgf_components_common.vehicle_mechanics.crest_moving_sequence_params_component (Runtime module namespace reference)
- cgf_components_common.vehicle_mechanics - **IMPORTS** -> cgf_components_common.vehicle_mechanics.staged_jet_boosters (Runtime module namespace reference)