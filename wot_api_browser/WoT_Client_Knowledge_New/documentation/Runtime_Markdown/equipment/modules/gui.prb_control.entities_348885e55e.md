# gui.prb_control.entities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities
- **Objects:** 4
- **Updated:** 2026-12-02 11:15:04

## Objects

### gui.prb_control.entities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "base", 
    "battle_session", 
    "e_sport", 
    "event", 
    "finiDevFunctional", 
    "initDevFunctional", 
    "listener", 
    "mapbox", 
    "maps_training", 
    "random", 
    "ranked", 
    "special_mode", 
    "stronghold", 
    "training", 
    "winback"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.finiDevFunctional

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.entities.initDevFunctional

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.event (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.listener (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.training (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.maps_training (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.e_sport (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.random (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.ranked (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.special_mode (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.battle_session (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.base (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.stronghold (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.winback (Runtime module namespace reference)
- gui.prb_control.entities - **IMPORTS** -> gui.prb_control.entities.mapbox (Runtime module namespace reference)