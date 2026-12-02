# frameworks_common.state_machine.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks_common.state_machine.events
- **Objects:** 5
- **Updated:** 2026-12-02 10:59:00

## Objects

### frameworks_common.state_machine.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/frameworks_common/state_machine/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "StateEvent", 
    "StringEvent", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.events.StateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.events.StateEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks_common.state_machine.events.StateEvent"
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.events.StringEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Events and Handlers

### frameworks_common.state_machine.events.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks_common.state_machine.events.StringEvent"
}

**Additional Topics:** Events and Handlers

## Relationships

- frameworks_common.state_machine.events.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- frameworks_common.state_machine.events.StringEvent - **DECLARES_PROPERTY** -> frameworks_common.state_machine.events.StringEvent.token (Runtime property descriptor)
- frameworks_common.state_machine.events - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks_common.state_machine.events.StateEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.events.StateEvent - **DECLARES_METHOD** -> frameworks_common.state_machine.events.StateEvent.getArgument (Runtime class dictionary)