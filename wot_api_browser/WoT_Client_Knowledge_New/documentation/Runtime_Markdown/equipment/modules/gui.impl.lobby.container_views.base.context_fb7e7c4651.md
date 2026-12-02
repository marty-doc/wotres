# gui.impl.lobby.container_views.base.context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.container_views.base.context
- **Objects:** 15
- **Updated:** 2026-12-02 11:11:13

## Objects

### gui.impl.lobby.container_views.base.context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/container_views/base/context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ContextBase", 
    "IItemsCache", 
    "TankmanContext", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.ContextBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "itemsCache", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.ContextBase.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.context.ContextBase"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.IItemsCache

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

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.container_views.base.context.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.container_views.base.context.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text

### gui.impl.lobby.container_views.base.context.TankmanContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_tankman", 
    "_tankmanCurrentVehicle", 
    "_tankmanID", 
    "_tankmanNativeVehicle", 
    "tankman", 
    "tankmanID", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.ContextBase"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.container_views.base.context.TankmanContext.tankman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.TankmanContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.container_views.base.context.TankmanContext.tankmanID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.context.TankmanContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.container_views.base.context.TankmanContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.context.TankmanContext"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

## Relationships

- gui.impl.lobby.container_views.base.context - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.container_views.base.context.TankmanContext - **INHERITS** -> gui.impl.lobby.container_views.base.context.ContextBase (Runtime class __bases__)
- gui.impl.lobby.container_views.base.context.TankmanContext - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.context.TankmanContext.tankmanID (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.TankmanContext - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.context.TankmanContext.tankman (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.TankmanContext - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.context.TankmanContext.update (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.container_views.base.context.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.context.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.context.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.context.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.container_views.base.context.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.context.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.context.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.context.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.context.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.container_views.base.context.ContextBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.context.ContextBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.context.ContextBase.update (Runtime class dictionary)