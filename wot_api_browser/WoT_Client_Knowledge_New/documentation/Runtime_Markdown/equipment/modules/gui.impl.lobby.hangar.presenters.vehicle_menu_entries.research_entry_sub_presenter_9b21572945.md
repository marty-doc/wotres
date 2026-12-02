# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter
- **Objects:** 39
- **Updated:** 2026-12-02 11:12:19

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/research_entry_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "IItemsCache", 
    "IPrbListener", 
    "ResearchEntrySubPresenter", 
    "VehicleMenuModel", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "getResearchInfo", 
    "json", 
    "showVehicleHubModules"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseMenuEntrySubPresenter__hangarSpace", 
    "_cameraController", 
    "_getMenuEntryState", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache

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

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ResearchEntrySubPresenter__getCounter", 
    "_ResearchEntrySubPresenter__getUnviewedResearchModules", 
    "_ResearchEntrySubPresenter__itemsCache", 
    "_ResearchEntrySubPresenter__onCameraEnabledChange", 
    "_ResearchEntrySubPresenter__onPrbEntitySwitched", 
    "_getEvents", 
    "_getListeners", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._ResearchEntrySubPresenter__getCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._ResearchEntrySubPresenter__getUnviewedResearchModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._ResearchEntrySubPresenter__onCameraEnabledChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._ResearchEntrySubPresenter__onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.getResearchInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehIntCD=, vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.showVehicleHubModules

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._ResearchEntrySubPresenter__getUnviewedResearchModules (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._ResearchEntrySubPresenter__getCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._ResearchEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._ResearchEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter.ResearchEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)