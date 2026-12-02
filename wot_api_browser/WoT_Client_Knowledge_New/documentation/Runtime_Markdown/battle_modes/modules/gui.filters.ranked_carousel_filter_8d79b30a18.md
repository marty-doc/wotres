# gui.filters.ranked_carousel_filter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.filters.ranked_carousel_filter
- **Objects:** 134
- **Updated:** 2026-12-02 11:05:05

## Objects

### gui.filters.ranked_carousel_filter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/filters/ranked_carousel_filter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLEPASS_CAROUSEL_FILTER_CLIENT_1", 
    "BattlePassCarouselFilter", 
    "BattlePassCriteriesGroup", 
    "EventCriteriesGroup", 
    "IRankedBattlesController", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "RANKED_CAROUSEL_FILTER_CLIENT_1", 
    "REQ_CRITERIA", 
    "RankedCarouselFilter", 
    "RankedCriteriesGroup", 
    "_logger", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLEPASS_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLEPASS_CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.BattlePassCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.BattlePassCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.BattlePassCarouselFilter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.BattlePassCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.BattlePassCarouselFilter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassCriteriesGroup__addGeneralBattlePassCriteria", 
    "_BattlePassCriteriesGroup__battlePassController", 
    "_BattlePassCriteriesGroup__isCommonProgression", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CustomizationCriteriesGroup"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.EventCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.EventCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.EventCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.EventCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.EventCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.IRankedBattlesController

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

### gui.filters.ranked_carousel_filter.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.filters.ranked_carousel_filter.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.RANKED_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RANKED_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.RANKED_CAROUSEL_FILTER_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RANKED_CAROUSEL_FILTER_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.RANKED_CAROUSEL_FILTER_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RANKED_CAROUSEL_FILTER_3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.RANKED_CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RANKED_CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.filters.ranked_carousel_filter.RankedCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.RankedCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RankedCriteriesGroup__rankedBattlesController", 
    "_rankedCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.RankedCriteriesGroup._rankedCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.RankedCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter.RankedCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.ranked_carousel_filter.RankedCriteriesGroup"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.filters.ranked_carousel_filter._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Logging and Diagnostics

## Relationships

- gui.filters.ranked_carousel_filter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.filters.ranked_carousel_filter.RankedCriteriesGroup - **INHERITS** -> gui.filters.battle_pass_carousel_filter.BattlePassCriteriesGroup (Runtime class __bases__)
- gui.filters.ranked_carousel_filter.RankedCriteriesGroup - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.RankedCriteriesGroup._rankedCriteria (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.RankedCriteriesGroup - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.RankedCriteriesGroup.update (Runtime class dictionary)
- gui.filters.ranked_carousel_filter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.IRankedBattlesController - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.filters.ranked_carousel_filter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.filters.ranked_carousel_filter.EventCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.filters.ranked_carousel_filter.EventCriteriesGroup - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.EventCriteriesGroup.update (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.EventCriteriesGroup - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.RankedCarouselFilter - **INHERITS** -> gui.filters.battle_pass_carousel_filter.BattlePassCarouselFilter (Runtime class __bases__)
- gui.filters.ranked_carousel_filter.BattlePassCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.filters.ranked_carousel_filter.BattlePassCarouselFilter - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.BattlePassCarouselFilter.load (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.BattlePassCarouselFilter - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.BattlePassCarouselFilter.save (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CustomizationCriteriesGroup (Runtime class __bases__)
- gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__addGeneralBattlePassCriteria (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup._BattlePassCriteriesGroup__isCommonProgression (Runtime class dictionary)
- gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup - **DECLARES_METHOD** -> gui.filters.ranked_carousel_filter.BattlePassCriteriesGroup.update (Runtime class dictionary)