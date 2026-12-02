# last_stand.gui.impl.lobby.platoon.platoon_search_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.platoon.platoon_search_view
- **Objects:** 75
- **Updated:** 2026-12-02 11:20:57

## Objects

### last_stand.gui.impl.lobby.platoon.platoon_search_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/platoon/platoon_search_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ExtSearchingDropdownModel", 
    "IPlatoonController", 
    "LSSearchView", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "SearchView", 
    "absolute_import", 
    "backport", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getSelectedDifficulty", 
    "setSelectedDifficulty"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.searching_dropdown_model.SearchingDropdownModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel.getSelectedDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel.setSelectedDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSSearchView__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_layoutID", 
    "_setBackgroundImage", 
    "_viewModelClass"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "QUEUE_INFO_UPDATE_TIME", 
    "_SearchView__addListeners", 
    "_SearchView__askForPlayerQueueInfo", 
    "_SearchView__cancelSearch", 
    "_SearchView__initButtons", 
    "_SearchView__onOutsideClick", 
    "_SearchView__onQueueInfoReceived", 
    "_SearchView__platoonCtrl", 
    "_SearchView__removeListeners", 
    "_SearchView__updateEstimatedTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_layoutID", 
    "_onLoading", 
    "_setBackgroundImage", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "resetState", 
    "searchTimestamp", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__askForPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__onQueueInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__updateEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.LSSearchView._setBackgroundImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.platoon.searching_dropdown_model.SearchingDropdownModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel.getSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel.setSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.ExtSearchingDropdownModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__initButtons (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__updateEstimatedTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__onQueueInfoReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__onOutsideClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._setBackgroundImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView._SearchView__askForPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.SearchView.resetState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon.platoon_search_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_search_view.IPlatoonController.getQueueType (Runtime class dictionary)