# gui.prb_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control
- **Objects:** 6
- **Updated:** 2026-12-02 11:15:04

## Objects

### gui.prb_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ctrl_events", 
    "dispatcher", 
    "entities", 
    "events_dispatcher", 
    "factories", 
    "formatters", 
    "invites", 
    "items", 
    "prbAutoInvitesProperty", 
    "prbDispatcherProperty", 
    "prbEntityProperty", 
    "prbInvitesProperty", 
    "prbPeripheriesHandlerProperty", 
    "prb_getters", 
    "prb_helpers", 
    "prb_utils", 
    "settings", 
    "storages", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.prbAutoInvitesProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.prbInvitesProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.prbPeripheriesHandlerProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.prb_control - **IMPORTS** -> gui.prb_control.prb_helpers (Runtime module namespace reference)
- gui.prb_control.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control.prbPeripheriesHandlerProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control - **IMPORTS** -> gui.prb_control.prb_utils (Runtime module namespace reference)
- gui.prb_control.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control - **IMPORTS** -> gui.prb_control.dispatcher (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.events_dispatcher (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.factories (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.ctrl_events (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.items (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.entities (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.storages (Runtime module namespace reference)
- gui.prb_control.prbAutoInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control - **IMPORTS** -> gui.prb_control.invites (Runtime module namespace reference)
- gui.prb_control - **IMPORTS** -> gui.prb_control.formatters (Runtime module namespace reference)