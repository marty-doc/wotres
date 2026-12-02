# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter
- **Objects:** 85
- **Updated:** 2026-12-02 11:12:18

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/easy_equip_entry_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "EasyEquipEntrySubPresenter", 
    "IEasyTankEquipController", 
    "IPlatoonController", 
    "IPrbListener", 
    "NOT_FULL_QS_AMMO_MULTILIER", 
    "VehicleMenuModel", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "isAvailableForVehicle", 
    "isVehicleUnavailable", 
    "showEasyTankEquipScreen"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EasyEquipEntrySubPresenter__easyTankEquipCtrl", 
    "_EasyEquipEntrySubPresenter__isAmmoNotFull", 
    "_EasyEquipEntrySubPresenter__onCameraEnabledChange", 
    "_EasyEquipEntrySubPresenter__onPlatoonMembersUpdate", 
    "_EasyEquipEntrySubPresenter__onPrbEntitySwitched", 
    "_EasyEquipEntrySubPresenter__onSettingsChange", 
    "_EasyEquipEntrySubPresenter__platoonCtrl", 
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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__isAmmoNotFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__onCameraEnabledChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.NOT_FULL_QS_AMMO_MULTILIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.g_currentVehicle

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.isAvailableForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.isVehicleUnavailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.showEasyTankEquipScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController.config (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__isAmmoNotFull (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EasyEquipEntrySubPresenter._EasyEquipEntrySubPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)