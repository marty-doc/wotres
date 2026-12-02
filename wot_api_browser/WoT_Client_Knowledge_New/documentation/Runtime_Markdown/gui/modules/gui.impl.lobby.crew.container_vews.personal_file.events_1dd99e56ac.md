# gui.impl.lobby.crew.container_vews.personal_file.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.personal_file.events
- **Objects:** 3
- **Updated:** 2026-12-02 11:11:18

## Objects

### gui.impl.lobby.crew.container_vews.personal_file.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/personal_file/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BasePersonalCaseComponentViewEvents", 
    "PersonalFileComponentViewEvents"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.crew.container_vews.personal_file.events.BasePersonalCaseComponentViewEvents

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

### gui.impl.lobby.crew.container_vews.personal_file.events.PersonalFileComponentViewEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents"
  ]
}

## Relationships

- gui.impl.lobby.crew.container_vews.personal_file.events.BasePersonalCaseComponentViewEvents - **INHERITS** -> gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.events.PersonalFileComponentViewEvents - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents (Runtime class __bases__)