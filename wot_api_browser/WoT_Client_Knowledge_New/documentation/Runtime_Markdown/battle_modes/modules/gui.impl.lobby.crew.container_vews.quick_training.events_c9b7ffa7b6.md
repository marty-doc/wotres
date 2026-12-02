# gui.impl.lobby.crew.container_vews.quick_training.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.quick_training.events
- **Objects:** 5
- **Updated:** 2026-12-02 11:11:21

## Objects

### gui.impl.lobby.crew.container_vews.quick_training.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/quick_training/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ComponentEventsBase", 
    "QuickTrainingViewEvents"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase.events

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase"
}

**Additional Topics:** User Interface, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.quick_training.events.QuickTrainingViewEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Events and Handlers

## Relationships

- gui.impl.lobby.crew.container_vews.quick_training.events.QuickTrainingViewEvents - **INHERITS** -> gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase.events (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.quick_training.events.ComponentEventsBase.debugEvents (Runtime class dictionary)