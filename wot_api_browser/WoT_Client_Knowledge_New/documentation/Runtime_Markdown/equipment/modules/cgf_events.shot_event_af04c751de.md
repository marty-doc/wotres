# cgf_events.shot_event

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cgf_events.shot_event
- **Objects:** 2
- **Updated:** 2026-12-02 10:57:57

## Objects

### cgf_events.shot_event

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_events/shot_event.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "absolute_import", 
    "game_events", 
    "postVehicleShotEvent"
  ]
}

**Additional Topics:** Events and Handlers

### cgf_events.shot_event.postVehicleShotEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entityGo, gunGO, gunIndex, shellType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- cgf_events.shot_event - **IMPORTS** -> cgf_modules.game_events (Runtime module namespace reference)
- cgf_events.shot_event - **IMPORTS** -> CGF (Runtime module namespace reference)