# gui.impl.lobby.crew.crew_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.crew_cm_handlers
- **Objects:** 24
- **Updated:** 2026-12-02 11:11:23

## Objects

### gui.impl.lobby.crew.crew_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/crew_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CREW", 
    "CrewContextMenuHandler", 
    "CrewTankmanContextMenuHandler", 
    "IItemsCache", 
    "VISIBLE_OPTIONS", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.CREW

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CHANGE_CREW_MEMBER", 
    "CHANGE_SPECIALIZATION", 
    "DISMISS", 
    "PERSONAL_FILE", 
    "QUICK_TRAINING", 
    "RETRAIN", 
    "SEND_TO_BARRACKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_clearFlashValues", 
    "_generateOptions", 
    "_initFlashValues", 
    "changeCrewMember", 
    "changeSpecialization", 
    "dismiss", 
    "itemsCache", 
    "retrain", 
    "sendToToBarracks", 
    "showPersonalFile", 
    "showQuickTraining"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.changeCrewMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.changeSpecialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.dismiss

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.retrain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.sendToToBarracks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.showPersonalFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.showQuickTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_generateOptions", 
    "_initFlashValues", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.crew.widget.crew_widget_cm_handlers.CrewContextMenuHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.impl.lobby.crew.crew_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.changeSpecialization (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.dismiss (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.showPersonalFile (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.changeCrewMember (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.retrain (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.sendToToBarracks (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.showQuickTraining (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler - **INHERITS** -> gui.impl.lobby.crew.widget.crew_widget_cm_handlers.CrewContextMenuHandler (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler - **DECLARES_METHOD** -> gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CREW - **INHERITS** -> __builtin__.object (Runtime class __bases__)