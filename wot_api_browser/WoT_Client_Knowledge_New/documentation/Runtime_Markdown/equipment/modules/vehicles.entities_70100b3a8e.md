# vehicles.entities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.entities
- **Objects:** 2
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.entities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/entities/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ShotParams", 
    "absolute_import", 
    "vehicle_events", 
    "vehicle_models", 
    "vehicle_trackers"
  ]
}

**Additional Topics:** Vehicles

### vehicles.entities.ShotParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "gunIndexDelayed", 
    "predictShooting", 
    "shellKindIdx", 
    "sourceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

## Relationships

- vehicles.entities - **IMPORTS** -> vehicles.entities.vehicle_trackers (Runtime module namespace reference)
- vehicles.entities - **IMPORTS** -> vehicles.entities.vehicle_events (Runtime module namespace reference)
- vehicles.entities.ShotParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities - **IMPORTS** -> vehicles.entities.vehicle_models (Runtime module namespace reference)