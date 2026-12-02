# last_stand.gui.impl.lobby.platoon.platoon_welcome_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.platoon.platoon_welcome_view
- **Objects:** 82
- **Updated:** 2026-12-02 11:20:58

## Objects

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/platoon/platoon_welcome_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ExtPlatoonDropdownModel", 
    "IPlatoonController", 
    "LSSearchView", 
    "LSWelcomeView", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "WelcomeView", 
    "absolute_import", 
    "backport", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel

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
    "gui.impl.gen.view_models.views.lobby.platoon.platoon_dropdown_model.PlatoonDropdownModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel.getSelectedDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel.setSelectedDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController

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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView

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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LSWelcomeView__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_layoutID", 
    "_onFind", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._onFind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.R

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

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Resources and Configuration

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onFind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSSearchView._setBackgroundImage (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._initButtons (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.hideSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onFind (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView - **INHERITS** -> gui.impl.lobby.platoon.view.platoon_welcome_view.WelcomeView (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.LSWelcomeView._onFind (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.IPlatoonController.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.platoon.platoon_dropdown_model.PlatoonDropdownModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel.getSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel.setSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.platoon.platoon_welcome_view.ExtPlatoonDropdownModel._initialize (Runtime class dictionary)