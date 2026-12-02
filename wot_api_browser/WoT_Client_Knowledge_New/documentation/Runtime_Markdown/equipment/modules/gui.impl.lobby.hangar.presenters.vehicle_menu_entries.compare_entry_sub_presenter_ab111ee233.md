# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter
- **Objects:** 48
- **Updated:** 2026-12-02 11:12:16

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/compare_entry_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "CompareEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "IPrbListener", 
    "IVehicleComparisonBasket", 
    "VehicleMenuModel", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CompareEntrySubPresenter__cmpBasket", 
    "_CompareEntrySubPresenter__handleCompare", 
    "_CompareEntrySubPresenter__onCameraEnabledChange", 
    "_CompareEntrySubPresenter__onCmpBasketChange", 
    "_CompareEntrySubPresenter__onPrbEntitySwitched", 
    "_CompareEntrySubPresenter__onVehCmpBasketStateChanged", 
    "_getEvents", 
    "_getListeners", 
    "_getState", 
    "onNavigate"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__handleCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onCameraEnabledChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onCmpBasketChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onVehCmpBasketStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.g_currentVehicle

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__handleCompare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onVehCmpBasketStateChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onCmpBasketChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter.CompareEntrySubPresenter._CompareEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)