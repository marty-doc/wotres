# gui.prb_control.entities.event.squad

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.event.squad
- **Objects:** 1
- **Updated:** 2026-12-02 11:15:22

## Objects

### gui.prb_control.entities.event.squad

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/event/squad/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "actions_handler", 
    "actions_validator", 
    "entity", 
    "scheduler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.event.squad - **IMPORTS** -> gui.prb_control.entities.event.squad.actions_handler (Runtime module namespace reference)
- gui.prb_control.entities.event.squad - **IMPORTS** -> gui.prb_control.entities.event.squad.scheduler (Runtime module namespace reference)
- gui.prb_control.entities.event.squad - **IMPORTS** -> gui.prb_control.entities.event.squad.actions_validator (Runtime module namespace reference)
- gui.prb_control.entities.event.squad - **IMPORTS** -> gui.prb_control.entities.event.squad.entity (Runtime module namespace reference)