# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter
- **Objects:** 133
- **Updated:** 2026-12-02 11:12:17

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/crew_auto_return_entry_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "CrewAutoReturnEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "EntryStateWithReason", 
    "IItemsCache", 
    "IPlatoonController", 
    "IPrbListener", 
    "NotificationPriorityLevel", 
    "REQ_CRITERIA", 
    "SystemMessages", 
    "TankmanAutoReturn", 
    "VehicleAutoReturnProcessor", 
    "VehicleMenuModel", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "events", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CrewAutoReturnEntrySubPresenter__handleAutoReturnToggleSwitch", 
    "_CrewAutoReturnEntrySubPresenter__itemsCache", 
    "_CrewAutoReturnEntrySubPresenter__onCameraEnabledChange", 
    "_CrewAutoReturnEntrySubPresenter__onPlatoonMembersUpdate", 
    "_CrewAutoReturnEntrySubPresenter__onPrbEntitySwitched", 
    "_CrewAutoReturnEntrySubPresenter__platoonCtrl", 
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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._CrewAutoReturnEntrySubPresenter__handleAutoReturnToggleSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._CrewAutoReturnEntrySubPresenter__onCameraEnabledChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._CrewAutoReturnEntrySubPresenter__onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._CrewAutoReturnEntrySubPresenter__onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.EntryStateWithReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanReturn"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn - **INHERITS** -> gui.shared.gui_items.processors.tankman.TankmanReturn (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.TankmanAutoReturn._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._CrewAutoReturnEntrySubPresenter__handleAutoReturnToggleSwitch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._CrewAutoReturnEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._CrewAutoReturnEntrySubPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.CrewAutoReturnEntrySubPresenter._CrewAutoReturnEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.EntryStateWithReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter.VehicleAutoReturnProcessor._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)