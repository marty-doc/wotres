# gui.lobby_state_machine.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lobby_state_machine.events
- **Objects:** 7
- **Updated:** 2026-12-02 11:14:25

## Objects

### gui.lobby_state_machine.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_state_machine/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NavigationEvent", 
    "SharedEvent", 
    "_BackNavigationEvent", 
    "_BackNavigationGeneratedNavigationEvent", 
    "_NonViewClosingBackNavigationEvent", 
    "_StopEvent", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.events.NavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.events.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.events._BackNavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.events._BackNavigationGeneratedNavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.events._NonViewClosingBackNavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.lobby_state_machine.events._BackNavigationEvent"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.lobby_state_machine.events._StopEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.lobby_state_machine.events.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.events.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.events.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.events._BackNavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.events._NonViewClosingBackNavigationEvent - **INHERITS** -> gui.lobby_state_machine.events._BackNavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.events._StopEvent - **INHERITS** -> gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.events._BackNavigationGeneratedNavigationEvent - **INHERITS** -> gui.shared.events.NavigationEvent (Runtime class __bases__)