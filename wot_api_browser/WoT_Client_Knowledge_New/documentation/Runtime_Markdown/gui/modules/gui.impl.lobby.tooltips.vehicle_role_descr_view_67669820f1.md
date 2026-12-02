# gui.impl.lobby.tooltips.vehicle_role_descr_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tooltips.vehicle_role_descr_view
- **Objects:** 130
- **Updated:** 2026-12-02 11:13:42

## Objects

### gui.impl.lobby.tooltips.vehicle_role_descr_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tooltips/vehicle_role_descr_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ACTION_TYPE_TO_LABEL", 
    "IItemsCache", 
    "IPrbListener", 
    "IRankedBattlesController", 
    "R", 
    "ROLE_TYPE_TO_LABEL", 
    "RoleActionModel", 
    "RolesViewModel", 
    "VehicleRolesTooltipView", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getActionsByRole"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.vehicle_role_descr_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getImage", 
    "setDescription", 
    "setImage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.setImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsRoleActionsEnabled", 
    "getRoleActionsType", 
    "getRoleBgImage", 
    "getRoleType", 
    "roleActions", 
    "setIsRoleActionsEnabled", 
    "setRoleBgImage", 
    "setRoleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getIsRoleActionsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleActionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleBgImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setIsRoleActionsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setRoleBgImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setRoleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehicleRolesTooltipView__itemsCache", 
    "_VehicleRolesTooltipView__rankedController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tooltips.vehicle_role_descr_view.getActionsByRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.VehicleRolesTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.setImage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RoleActionModel.getImage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.roleActions (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setRoleType (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleBgImage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setIsRoleActionsEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getIsRoleActionsEnabled (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.setRoleBgImage (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleActionsType (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.RolesViewModel.getRoleType (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.vehicle_role_descr_view.IItemsCache.onDisconnected (Runtime class dictionary)