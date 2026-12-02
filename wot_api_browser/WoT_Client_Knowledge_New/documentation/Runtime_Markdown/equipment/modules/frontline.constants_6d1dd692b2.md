# frontline.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.constants
- **Objects:** 4
- **Updated:** 2026-12-02 10:59:00

## Objects

### frontline.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/constants/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "absolute_import", 
    "aliases", 
    "common", 
    "invalidateVehicleMarkerState", 
    "isAvatarReady", 
    "isPlayerAvatar"
  ]
}

### frontline.constants.invalidateVehicleMarkerState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity, vehData, markerData, state, stateCallBack)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD, Security and Validation, Vehicles

### frontline.constants.isAvatarReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### frontline.constants.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

## Relationships

- frontline.constants - **IMPORTS** -> frontline.constants.common (Runtime module namespace reference)
- frontline.constants - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.constants - **IMPORTS** -> frontline.constants.aliases (Runtime module namespace reference)