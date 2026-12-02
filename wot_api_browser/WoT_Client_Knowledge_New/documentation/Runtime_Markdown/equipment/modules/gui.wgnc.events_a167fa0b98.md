# gui.wgnc.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgnc.events
- **Objects:** 3
- **Updated:** 2026-12-02 11:18:03

## Objects

### gui.wgnc.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgnc/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Event", 
    "_WGNCEvents", 
    "g_wgncEvents"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.events._WGNCEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WGNCEvents__eManager", 
    "clear", 
    "onItemActionFired", 
    "onItemShowByAction", 
    "onItemShowByDefault", 
    "onItemUpdatedByAction", 
    "onProxyDataItemShowByDefault"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.wgnc.events._WGNCEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgnc.events._WGNCEvents"
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.wgnc.events._WGNCEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgnc.events._WGNCEvents - **DECLARES_METHOD** -> gui.wgnc.events._WGNCEvents.clear (Runtime class dictionary)
- gui.wgnc.events - **IMPORTS** -> Event (Runtime module namespace reference)