# gui.event_boards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.event_boards
- **Objects:** 18
- **Updated:** 2026-12-02 11:05:01

## Objects

### gui.event_boards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/event_boards/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IEventBoardController", 
    "event_boards_controller", 
    "event_boards_items", 
    "event_boards_timer", 
    "getEventServicesConfig", 
    "listener", 
    "settings"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.event_boards.IEventBoardController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.getEventsSettingsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### gui.event_boards.IEventBoardController.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.IEventBoardController.getHangarFlagData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.IEventBoardController.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.getMyEventsTopData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.getMyLeaderboardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.getPlayerProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.event_boards.IEventBoardController.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.isElenQuestsStatusWrong

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.event_boards.IEventBoardController.joinEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.leaveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.event_boards.IEventBoardController.updateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.event_boards.IEventBoardController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.event_boards.getEventServicesConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

## Relationships

- gui.event_boards - **IMPORTS** -> gui.event_boards.event_boards_timer (Runtime module namespace reference)
- gui.event_boards - **IMPORTS** -> gui.event_boards.settings (Runtime module namespace reference)
- gui.event_boards - **IMPORTS** -> gui.event_boards.event_boards_controller (Runtime module namespace reference)
- gui.event_boards - **IMPORTS** -> gui.event_boards.listener (Runtime module namespace reference)
- gui.event_boards - **IMPORTS** -> gui.event_boards.event_boards_items (Runtime module namespace reference)
- gui.event_boards.IEventBoardController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.event_boards.IEventBoardController - **DECLARES_METHOD** -> gui.event_boards.IEventBoardController.getEvents (Runtime class dictionary)