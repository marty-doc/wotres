# gui.impl.lobby.crew.container_vews.common.base_personal_case_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.common.base_personal_case_events
- **Objects:** 5
- **Updated:** 2026-12-02 11:11:16

## Objects

### gui.impl.lobby.crew.container_vews.common.base_personal_case_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BasePersonalCaseComponentViewEvents", 
    "ComponentEventsBase"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents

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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase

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

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase.events

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents - **INHERITS** -> gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase.events (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_events.ComponentEventsBase.debugEvents (Runtime class dictionary)