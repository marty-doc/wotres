# gui.impl.lobby.crew.container_vews.service_record.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.impl.lobby.crew.container_vews.service_record.controller
- **Objects:** 15
- **Updated:** 2026-12-02 11:11:23

## Objects

### gui.impl.lobby.crew.container_vews.service_record.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/container_vews/service_record/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BasePersonalCaseComponentViewEvents", 
    "BasePersonalCaseController", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "ServiceRecordInteractionController", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseComponentViewEvents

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

### gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController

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

### gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController._onChangeVehicleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController._onRetrainClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.Event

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

### gui.impl.lobby.crew.container_vews.service_record.controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.Event"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "_onCacheResync", 
    "onChangeTankman"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.impl.lobby.crew.container_vews.service_record.controller.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController - **INHERITS** -> gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController._onRetrainClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseController._onChangeVehicleClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.controller.BasePersonalCaseComponentViewEvents - **INHERITS** -> gui.impl.lobby.container_views.base.events.ComponentEventsBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController - **INHERITS** -> gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.ServiceRecordInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.service_record.controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.service_record.controller.Event - **DECLARES_METHOD** -> gui.impl.lobby.crew.container_vews.service_record.controller.Event.clear (Runtime class dictionary)