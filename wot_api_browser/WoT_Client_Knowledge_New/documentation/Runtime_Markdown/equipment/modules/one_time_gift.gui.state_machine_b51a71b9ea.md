# one_time_gift.gui.state_machine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.state_machine
- **Objects:** 4
- **Updated:** 2026-12-02 11:22:15

## Objects

### one_time_gift.gui.state_machine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/state_machine/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "OTGEvent", 
    "OneTimeGiftStateMachine", 
    "absolute_import", 
    "machine", 
    "state_helpers", 
    "states"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.OTGEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIRM", 
    "ENTRY_POINT_CLICK", 
    "ERROR", 
    "INFO_CLICK", 
    "INTRO_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.state_machine.OneTimeGiftStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

**Additional Topics:** User Interface

### one_time_gift.gui.state_machine.OneTimeGiftStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.state_machine.OneTimeGiftStateMachine"
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- one_time_gift.gui.state_machine - **IMPORTS** -> one_time_gift.gui.state_machine.machine (Runtime module namespace reference)
- one_time_gift.gui.state_machine - **IMPORTS** -> one_time_gift.gui.state_machine.state_helpers (Runtime module namespace reference)
- one_time_gift.gui.state_machine.OneTimeGiftStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- one_time_gift.gui.state_machine.OneTimeGiftStateMachine - **DECLARES_METHOD** -> one_time_gift.gui.state_machine.OneTimeGiftStateMachine.configure (Runtime class dictionary)
- one_time_gift.gui.state_machine - **IMPORTS** -> one_time_gift.gui.state_machine.states (Runtime module namespace reference)
- one_time_gift.gui.state_machine.OTGEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)