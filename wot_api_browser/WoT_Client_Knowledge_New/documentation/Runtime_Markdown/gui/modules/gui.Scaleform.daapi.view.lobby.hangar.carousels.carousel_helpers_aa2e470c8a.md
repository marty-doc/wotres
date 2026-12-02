# gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers
- **Objects:** 6
- **Updated:** 2026-12-02 11:01:27

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/carousel_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PRE_QUEUE_RESTRICTION", 
    "absolute_import", 
    "backport", 
    "getTypeUserName", 
    "getUnsuitable2queueTooltip", 
    "makeTooltip", 
    "text_styles", 
    "toRomanRangeString"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers.PRE_QUEUE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers.getTypeUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehType, isElite)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers.getUnsuitable2queueTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validationResult, resPath, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers.toRomanRangeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.carousel_helpers.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)