# vehicles.entities.vehicle_models.client_shot_params

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.entities.vehicle_models.client_shot_params
- **Objects:** 3
- **Updated:** 2026-12-02 11:23:23

## Objects

### vehicles.entities.vehicle_models.client_shot_params

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/entities/vehicle_models/client_shot_params.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ShotParams", 
    "absolute_import", 
    "reprSlots", 
    "typing"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_models.client_shot_params.ShotParams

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.entities.vehicle_models.client_shot_params.reprSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

## Relationships

- vehicles.entities.vehicle_models.client_shot_params.ShotParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_models.client_shot_params - **IMPORTS** -> typing (Runtime module namespace reference)