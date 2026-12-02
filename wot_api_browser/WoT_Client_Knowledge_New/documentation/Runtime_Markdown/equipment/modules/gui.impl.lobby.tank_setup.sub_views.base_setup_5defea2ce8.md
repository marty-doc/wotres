# gui.impl.lobby.tank_setup.sub_views.base_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.sub_views.base_setup
- **Objects:** 54
- **Updated:** 2026-12-02 11:13:35

## Objects

### gui.impl.lobby.tank_setup.sub_views.base_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/sub_views/base_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseSetupSubView", 
    "BaseSubModelView", 
    "BaseVehSectionContext", 
    "IItemsCache", 
    "TankSetupAsyncCommandLock", 
    "_logger", 
    "await_callback", 
    "dependency", 
    "logging", 
    "playSectionSelectSound", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_BaseSetupSubView__onSlotAction", 
    "_BaseSetupSubView__slotActions", 
    "_BaseSetupSubView__updateTabVisitedState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSlotAction", 
    "_asyncActionLock", 
    "_createFilter", 
    "_createTabsController", 
    "_curSlotID", 
    "_currentTabName", 
    "_filter", 
    "_getSectionContext", 
    "_interactor", 
    "_itemsCache", 
    "_onConfirm", 
    "_onFilterChanged", 
    "_onFilterReset", 
    "_onTabChanged", 
    "_provider", 
    "_removeListeners", 
    "_setTab", 
    "_tabsController", 
    "_updateItemByFilter", 
    "_updateSlots", 
    "_updateTabs", 
    "canQuit", 
    "getInteractor", 
    "onLoading", 
    "onSlotAction", 
    "revertItem", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._BaseSetupSubView__onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._BaseSetupSubView__updateTabVisitedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._addSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._createFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._getSectionContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onConfirm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onFilterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onFilterReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._setTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateItemByFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.canQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.getInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseVehSectionContext__slotID", 
    "slotID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext.slotID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TankSetupAsyncCommandLock__inProcess", 
    "_lock", 
    "_unlock", 
    "isLocked", 
    "tryAsyncCommand", 
    "tryAsyncCommandWithCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock._lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock"
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock._unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock"
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock"
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.tryAsyncCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock"
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.playSectionSelectSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Sound and Audio, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_setup.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.sub_views.base_setup - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.sub_views.base_setup.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._addSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.getInteractor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateItemByFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onConfirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._getSectionContext (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onFilterReset (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onTabChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._createFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._setTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._BaseSetupSubView__updateTabVisitedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._BaseSetupSubView__onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._onFilterChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseVehSectionContext.slotID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock._unlock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock._lock (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.TankSetupAsyncCommandLock.tryAsyncCommand (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_setup.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_setup - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.sub_views.base_setup - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)