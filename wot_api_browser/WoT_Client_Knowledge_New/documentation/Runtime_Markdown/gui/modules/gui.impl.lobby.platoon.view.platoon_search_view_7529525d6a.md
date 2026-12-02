# gui.impl.lobby.platoon.view.platoon_search_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.platoon.view.platoon_search_view
- **Objects:** 182
- **Updated:** 2026-12-02 11:13:06

## Objects

### gui.impl.lobby.platoon.view.platoon_search_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/view/platoon_search_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BonusState", 
    "CallbackDelayer", 
    "IPlatoonController", 
    "PlatoonDropdownEvent", 
    "PopOverWindowModel", 
    "Position", 
    "PreloadableWindow", 
    "QUEUE_TYPE", 
    "R", 
    "SearchView", 
    "SearchWindow", 
    "SearchingDropdownModel", 
    "SquadBonusTooltipContent", 
    "TiersLimitSubview", 
    "UNDEFINED_ESTIMATED_TIME", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowView", 
    "_logger", 
    "backport", 
    "dependency", 
    "formatSearchEstimatedTime", 
    "g_eventBus", 
    "g_playerEvents", 
    "getPlatoonBonusState", 
    "getQueueInfoByQueueType", 
    "logging", 
    "prb_getters", 
    "time"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.BonusState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController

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

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.PlatoonDropdownEvent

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

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel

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

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getBoundHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getBoundWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getBoundX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getBoundY

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getDirectionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getIsCloseBtnVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setBoundHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setBoundWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setBoundX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setBoundY

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setDirectionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setIsCloseBtnVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_search_view.Position

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Position(x, y)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "x", 
    "y"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.Position._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.Position"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.Position._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Position object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.Position"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.Position._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Position object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.Position"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.Position.x

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.Position"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.Position.y

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.Position"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow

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

### gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow._isPreloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_search_view.R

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

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView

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

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__askForPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__initButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__onOutsideClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__onQueueInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__updateEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView._viewModelClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SearchWindow__platoonCtrl", 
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

### gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow.popOverModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow.preBattleView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow"
}

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "cancelSearch", 
    "getBackgroundImage", 
    "getCancelSearchType", 
    "getEstimatedTime", 
    "getHasCreditsBonus", 
    "getHasXpBonus", 
    "getSearchStartTime", 
    "getSeekers", 
    "onOutsideClick", 
    "setBackgroundImage", 
    "setEstimatedTime", 
    "setHasCreditsBonus", 
    "setHasXpBonus", 
    "setSearchStartTime", 
    "setSeekers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.cancelSearch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getCancelSearchType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getHasCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getHasXpBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getSearchStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getSeekers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setEstimatedTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setHasCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setHasXpBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setSearchStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setSeekers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_TiersLimitSubview__addListeners", 
    "_TiersLimitSubview__lobbyContext", 
    "_TiersLimitSubview__onMembersUpdate", 
    "_TiersLimitSubview__onReset", 
    "_TiersLimitSubview__onServerSettingsChange", 
    "_TiersLimitSubview__onSettingsChanged", 
    "_TiersLimitSubview__onShow", 
    "_TiersLimitSubview__platoonCtrl", 
    "_TiersLimitSubview__removeListeners", 
    "_TiersLimitSubview__settingsCore", 
    "_TiersLimitSubview__updateSettingsButtonIsPressedState", 
    "_TiersLimitSubview__updateTierFilterString", 
    "_TiersLimitSubview__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTipContent", 
    "hideSettings", 
    "resetState", 
    "setShowCallback", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.hideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.resetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.setShowCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.UNDEFINED_ESTIMATED_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewFlags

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

### gui.impl.lobby.platoon.view.platoon_search_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.platoon_search_view.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.WindowFlags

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

### gui.impl.lobby.platoon.view.platoon_search_view.WindowLayer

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

### gui.impl.lobby.platoon.view.platoon_search_view.WindowView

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

### gui.impl.lobby.platoon.view.platoon_search_view.WindowView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_search_view.WindowView"
}

### gui.impl.lobby.platoon.view.platoon_search_view._logger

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

### gui.impl.lobby.platoon.view.platoon_search_view.formatSearchEstimatedTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.platoon_search_view.getPlatoonBonusState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.platoon_search_view.getQueueInfoByQueueType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueInfo, queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

## Relationships

- gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow - **INHERITS** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow.preBattleView (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow.show (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchWindow.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__updateEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__onQueueInfoReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView._SearchView__askForPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchView - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchView.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.destroy (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_search_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_search_view.Position - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.Position._make (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.Position._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.Position._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.Position - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.Position.y (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.Position - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.Position.x (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.setShowCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onShow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__onReset (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.WindowView - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.WindowView - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.WindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_search_view - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow.preload (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow._isPreloading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PreloadableWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setSearchStartTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setSeekers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getCancelSearchType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getSearchStartTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setHasCreditsBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.setHasXpBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getSeekers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getHasXpBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.getHasCreditsBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel.cancelSearch (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.SearchingDropdownModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **INHERITS** -> gui.impl.gen.view_models.windows.window_model.WindowModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getBoundHeight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getIsCloseBtnVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setBoundHeight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setDirectionType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setBoundWidth (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setBoundY (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setBoundX (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.setIsCloseBtnVisible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getBoundWidth (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getDirectionType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getBoundY (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.PopOverWindowModel.getBoundX (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_search_view.BonusState - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view - **IMPORTS** -> time (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.platoon_search_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_search_view.PlatoonDropdownEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)