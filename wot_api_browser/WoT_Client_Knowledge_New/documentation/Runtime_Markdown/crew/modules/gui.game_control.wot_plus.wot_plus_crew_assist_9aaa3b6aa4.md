# gui.game_control.wot_plus.wot_plus_crew_assist

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.game_control.wot_plus.wot_plus_crew_assist
- **Objects:** 114
- **Updated:** 2026-12-02 11:05:37

## Objects

### gui.game_control.wot_plus.wot_plus_crew_assist

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus/wot_plus_crew_assist.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CrewAssistantCtrl", 
    "CrewCache", 
    "EVENT_BUS_SCOPE", 
    "IPlatoonController", 
    "IWotPlusController", 
    "PREBATTLE_TYPE", 
    "SharedEvent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CREW_ASSIST_DATA_CHANGED", 
    "_SUPPORTED_PREBATTLE_TYPES", 
    "_formEmptyResponse", 
    "_onConfigModelUpdated", 
    "_platoonCtrl", 
    "_wotPlusCtrl", 
    "deleteClientCacheFile", 
    "destroy", 
    "fillLoadouts", 
    "getOrderSets", 
    "hasOrderSets", 
    "heatCache", 
    "isEnabled", 
    "refresh", 
    "remoteClientCacheUpdatedAt", 
    "start", 
    "validateOrderSets"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl._formEmptyResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.deleteClientCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.fillLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.getOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.hasOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.heatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.remoteClientCacheUpdatedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.validateOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.CrewCache.getLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.CrewCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.wot_plus.wot_plus_crew_assist.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.wot_plus.wot_plus_crew_assist.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.wot_plus.wot_plus_crew_assist.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_crew_assist.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.fillLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.hasOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.isEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl._formEmptyResponse (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.refresh (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl._onConfigModelUpdated (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.getOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.validateOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_crew_assist - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_crew_assist.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewCache - **INHERITS** -> gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_crew_assist.CrewCache - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.CrewCache.getLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_crew_assist - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_crew_assist - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_crew_assist - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_crew_assist - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.startSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_crew_assist.IPlatoonController.getQueueType (Runtime class dictionary)