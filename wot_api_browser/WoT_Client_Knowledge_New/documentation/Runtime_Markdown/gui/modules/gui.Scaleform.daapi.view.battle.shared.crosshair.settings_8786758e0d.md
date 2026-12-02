# gui.Scaleform.daapi.view.battle.shared.crosshair.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.crosshair.settings
- **Objects:** 8
- **Updated:** 2026-12-02 11:00:45

## Objects

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/crosshair/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CROSSHAIR_CONTAINER_SWF", 
    "CROSSHAIR_INIT_CALLBACK", 
    "CROSSHAIR_ITEM_PATH_FORMAT", 
    "CROSSHAIR_RADIUS_MC_NAME", 
    "CROSSHAIR_ROOT_PATH", 
    "ROOT_SWF_CONSTANTS", 
    "SHOT_RESULT_TO_ALT_COLOR", 
    "SHOT_RESULT_TO_DEFAULT_COLOR", 
    "SPG_GUN_MARKER_ELEMENTS_COUNT", 
    "absolute_import", 
    "aih_constants"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_CONTAINER_SWF

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleCrosshairsApp.swf

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_INIT_CALLBACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

registerCrosshairPanel

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_ITEM_PATH_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_level0.root.main.{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_RADIUS_MC_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

radiusMC

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.CROSSHAIR_ROOT_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

root.main

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.ROOT_SWF_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_CROSSHAIRS_REGISTER_CALLBACK", 
    "BATTLE_VEHICLE_MARKERS_REGISTER_CALLBACK", 
    "WAITING_TRANSITION_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.crosshair.settings.SPG_GUN_MARKER_ELEMENTS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

37

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Aiming and Accuracy

## Relationships

- gui.Scaleform.daapi.view.battle.shared.crosshair.settings.ROOT_SWF_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.crosshair.settings - **IMPORTS** -> aih_constants (Runtime module namespace reference)