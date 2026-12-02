# gui.gift_system.requesters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.gift_system.requesters
- **Objects:** 1
- **Updated:** 2026-12-02 11:05:50

## Objects

### gui.gift_system.requesters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/requesters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "base_requester", 
    "history_requester", 
    "state_requester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.gift_system.requesters - **IMPORTS** -> gui.gift_system.requesters.state_requester (Runtime module namespace reference)
- gui.gift_system.requesters - **IMPORTS** -> gui.gift_system.requesters.history_requester (Runtime module namespace reference)
- gui.gift_system.requesters - **IMPORTS** -> gui.gift_system.requesters.base_requester (Runtime module namespace reference)