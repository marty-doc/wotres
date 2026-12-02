# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter
- **Objects:** 92
- **Updated:** 2026-12-02 11:12:20

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/vehicle_skill_tree_entry_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "EVENT_BUS_SCOPE", 
    "ExtendedMoney", 
    "IPlatoonController", 
    "IPrbListener", 
    "IVehiclePostProgressionController", 
    "VehicleMenuModel", 
    "VehicleSkillTreeEntrySubPresenter", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "needToShowCounter", 
    "showVehicleHubVehSkillTree"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.isXPCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.vehXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.getInvalidProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, existingIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.isDisabledFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.isExistsFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.processVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleSkillTreeEntrySubPresenter__onCameraEnabledChange", 
    "_VehicleSkillTreeEntrySubPresenter__onPlatoonMembersUpdate", 
    "_VehicleSkillTreeEntrySubPresenter__onPrbEntitySwitched", 
    "_VehicleSkillTreeEntrySubPresenter__platoonCtrl", 
    "_VehicleSkillTreeEntrySubPresenter__postProgressionCtrl", 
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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._VehicleSkillTreeEntrySubPresenter__onCameraEnabledChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._VehicleSkillTreeEntrySubPresenter__onPlatoonMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._VehicleSkillTreeEntrySubPresenter__onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter.onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.g_currentVehicle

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.needToShowCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.showVehicleHubVehSkillTree

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney - **INHERITS** -> gui.shared.money.Money (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.ExtendedMoney.xp (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._VehicleSkillTreeEntrySubPresenter__onPlatoonMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._VehicleSkillTreeEntrySubPresenter__onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleSkillTreeEntrySubPresenter._VehicleSkillTreeEntrySubPresenter__onCameraEnabledChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)