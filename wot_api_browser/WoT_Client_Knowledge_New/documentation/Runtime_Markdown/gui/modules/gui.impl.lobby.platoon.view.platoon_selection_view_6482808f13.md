# gui.impl.lobby.platoon.view.platoon_selection_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.platoon.view.platoon_selection_view
- **Objects:** 105
- **Updated:** 2026-12-02 11:13:06

## Objects

### gui.impl.lobby.platoon.view.platoon_selection_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/view/platoon_selection_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IPlatoonController", 
    "PlatoonDropdownEvent", 
    "PopOverWindowModel", 
    "PreloadableWindow", 
    "R", 
    "SelectionWindow", 
    "ViewFlags", 
    "WelcomeView", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowView", 
    "_logger", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "strButtons"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController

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

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.PlatoonDropdownEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBoundHeight", 
    "getBoundWidth", 
    "getBoundX", 
    "getBoundY", 
    "getDirectionType", 
    "getIsCloseBtnVisible", 
    "setBoundHeight", 
    "setBoundWidth", 
    "setBoundX", 
    "setBoundY", 
    "setDirectionType", 
    "setIsCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.gen.view_models.windows.window_model.WindowModel"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundY

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getDirectionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getIsCloseBtnVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundY

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setDirectionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setIsCloseBtnVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isPreloading", 
    "_onContentReady", 
    "preload"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow._isPreloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.R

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

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SelectionWindow__platoonCtrl", 
    "_finalize", 
    "_onContentReady", 
    "hide", 
    "popOverModel", 
    "preBattleView", 
    "show"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.popOverModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.preBattleView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow"
}

### gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView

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

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__showSettingsCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__updateFindButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onFind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._setBattleTypeRelatedProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_selection_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.lobby.platoon.view.platoon_selection_view.WindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_selection_view.WindowView"
}

### gui.impl.lobby.platoon.view.platoon_selection_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.platoon.view.platoon_selection_view.strButtons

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

## Relationships

- gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow.preload (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow._isPreloading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PreloadableWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **INHERITS** -> gui.impl.gen.view_models.windows.window_model.WindowModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundHeight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getIsCloseBtnVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundHeight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setDirectionType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundWidth (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundY (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setBoundX (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.setIsCloseBtnVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundWidth (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getDirectionType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundY (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.PopOverWindowModel.getBoundX (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_selection_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onFind (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow - **INHERITS** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.show (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_selection_view.SelectionWindow.preBattleView (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_selection_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_selection_view.WindowView - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_selection_view.WindowView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_selection_view.WindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_selection_view.PlatoonDropdownEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)