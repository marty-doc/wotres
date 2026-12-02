# gui.impl.lobby.dog_tags.ranked_efficiency_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.dog_tags.ranked_efficiency_tooltip
- **Objects:** 134
- **Updated:** 2026-12-02 11:11:54

## Objects

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dog_tags/ranked_efficiency_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "ComponentViewType", 
    "EFFICIENCY_DIGITS", 
    "IItemsCache", 
    "IRankedBattlesController", 
    "R", 
    "RankedDossierKeys", 
    "RankedEfficiencyTooltip", 
    "RankedEfficiencyTooltipModel", 
    "RankedSeasonEfficiencyModel", 
    "SeasonResultTokenPatterns", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.EFFICIENCY_DIGITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedDossierKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_RankedEfficiencyTooltip__addCurrentSeason", 
    "_RankedEfficiencyTooltip__addFutureSeasons", 
    "_RankedEfficiencyTooltip__addPassedSeasons", 
    "_RankedEfficiencyTooltip__checkInLeague", 
    "_RankedEfficiencyTooltip__getPassedSeasonEfficiency", 
    "_RankedEfficiencyTooltip__getSeasonModel", 
    "_RankedEfficiencyTooltip__itemsCache", 
    "_RankedEfficiencyTooltip__rankedController", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addFutureSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addPassedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsArr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__checkInLeague

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getPassedSeasonEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getSeasonModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "setItems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.getItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "EFFICIENCY_BEST", 
    "EFFICIENCY_DEFAULT", 
    "EFFICIENCY_OUT_OF_LEAGUE", 
    "PERIOD_CURRENT", 
    "PERIOD_FUTURE", 
    "PERIOD_PAST", 
    "WAITING_AWARDS", 
    "_initialize", 
    "getEfficiencyState", 
    "getPeriodState", 
    "getValue", 
    "setEfficiencyState", 
    "setPeriodState", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getEfficiencyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getPeriodState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setEfficiencyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setPeriodState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.SeasonResultTokenPatterns

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "RANKED_OFF_BANNED", 
    "RANKED_OFF_BRONZE_LEAGUE_TOKEN", 
    "RANKED_OFF_GOLD_LEAGUE_TOKEN", 
    "RANKED_OFF_ROLLED", 
    "RANKED_OFF_SILVER_LEAGUE_TOKEN", 
    "RANKED_OFF_SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings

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

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedDossierKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addCurrentSeason (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addPassedSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__addFutureSeasons (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getPassedSeasonEfficiency (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__getSeasonModel (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltip._RankedEfficiencyTooltip__checkInLeague (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.SeasonResultTokenPatterns - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.getItemsType (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.getItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel.setItems (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedEfficiencyTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setEfficiencyState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.setPeriodState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getPeriodState (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getValue (Runtime class dictionary)
- gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel - **DECLARES_METHOD** -> gui.impl.lobby.dog_tags.ranked_efficiency_tooltip.RankedSeasonEfficiencyModel.getEfficiencyState (Runtime class dictionary)