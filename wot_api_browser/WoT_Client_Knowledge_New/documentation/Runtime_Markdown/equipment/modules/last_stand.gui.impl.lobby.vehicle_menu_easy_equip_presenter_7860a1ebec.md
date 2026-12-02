# last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter
- **Objects:** 20
- **Updated:** 2026-12-02 11:21:03

## Objects

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/vehicle_menu_easy_equip_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "IPrbListener", 
    "LSEasyEquipMenuEntrySubPresenter", 
    "VehicleMenuModel", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter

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

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener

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

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getState", 
    "onNavigate"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

## Relationships

- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter._getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.LSEasyEquipMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter.VehicleMenuModel._initialize (Runtime class dictionary)