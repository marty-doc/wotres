# frontline

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline
- **Objects:** 4
- **Updated:** 2026-12-02 10:59:00

## Objects

### frontline

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "FLReplayController", 
    "absolute_import", 
    "constants", 
    "frontline_account_settings", 
    "gui", 
    "invalidateVehicleMarkerState", 
    "isAvatarReady", 
    "isPlayerAvatar"
  ]
}

### frontline.invalidateVehicleMarkerState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity, vehData, markerData, state, stateCallBack)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD, Security and Validation, Vehicles

### frontline.isAvatarReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### frontline.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

## Relationships

- frontline - **IMPORTS** -> frontline.frontline_account_settings (Runtime module namespace reference)
- frontline - **IMPORTS** -> frontline.FLReplayController (Runtime module namespace reference)
- frontline - **IMPORTS** -> frontline.gui (Runtime module namespace reference)
- frontline - **IMPORTS** -> frontline.constants (Runtime module namespace reference)
- frontline - **IMPORTS** -> BigWorld (Runtime module namespace reference)