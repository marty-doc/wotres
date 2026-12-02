# gui.impl.lobby.container_views.base.controllers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.impl.lobby.container_views.base.controllers
- **Objects:** 23
- **Updated:** 2026-12-02 11:11:13

## Objects

### gui.impl.lobby.container_views.base.controllers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/container_views/base/controllers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ComponentEventsBase", 
    "Event", 
    "IItemsCache", 
    "InteractionController", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.ComponentEventsBase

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

**Additional Topics:** User Interface

### gui.impl.lobby.container_views.base.controllers.ComponentEventsBase.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.ComponentEventsBase"
}

**Additional Topics:** User Interface

### gui.impl.lobby.container_views.base.controllers.ComponentEventsBase.events

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.ComponentEventsBase"
}

**Additional Topics:** User Interface

### gui.impl.lobby.container_views.base.controllers.Event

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

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.controllers.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.Event"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.controllers.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.container_views.base.controllers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.InteractionController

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.InteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.controllers.InteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.controllers.InteractionController.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.container_views.base.controllers.InteractionController.eventsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.controllers.InteractionController.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.container_views.base.controllers.InteractionController.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.controllers.InteractionController.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.controllers.InteractionController.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.controllers.InteractionController"
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.impl.lobby.container_views.base.controllers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.container_views.base.controllers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.container_views.base.controllers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.controllers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.controllers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.controllers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.controllers.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.controllers.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.controllers.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.container_views.base.controllers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.container_views.base.controllers.ComponentEventsBase - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.container_views.base.controllers.ComponentEventsBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.ComponentEventsBase.events (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.ComponentEventsBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.ComponentEventsBase.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.controllers.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.container_views.base.controllers.Event - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.controllers.Event.clear (Runtime class dictionary)