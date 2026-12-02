# gui.impl.lobby.crew.container_vews.common.base_personal_case_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.common.base_personal_case_controller
- **Objects:** 21
- **Updated:** 2026-12-02 11:11:16

## Objects

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BasePersonalCaseComponentViewEvents", 
    "BasePersonalCaseController", 
    "Event", 
    "InteractionController", 
    "event_dispatcher", 
    "showRetrainSingleDialog", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseComponentViewEvents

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

**Additional Topics:** User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "_onChangeVehicleClick", 
    "_onRetrainClick"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._onChangeVehicleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._onRetrainClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "context", 
    "eventsProvider", 
    "itemsCache", 
    "refresh", 
    "subscribe", 
    "unsubscribe", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.eventsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.showRetrainSingleDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController - **INHERITS** -> gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._onRetrainClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController._onChangeVehicleClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseComponentViewEvents - **INHERITS** -> gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.Event.clear (Runtime class dictionary)