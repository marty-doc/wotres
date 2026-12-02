# vehicle_systems.instant_status_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_systems.instant_status_helpers
- **Objects:** 3
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.instant_status_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/instant_status_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "InstantStatuses", 
    "absolute_import", 
    "invokeInstantStatusForVehicle", 
    "invokeShotsDoneStatus"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.instant_status_helpers.invokeInstantStatusForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, instantStatusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.instant_status_helpers.invokeShotsDoneStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.instant_status_helpers - **IMPORTS** -> InstantStatuses (Runtime module namespace reference)
- vehicle_systems.instant_status_helpers - **IMPORTS** -> CGF (Runtime module namespace reference)