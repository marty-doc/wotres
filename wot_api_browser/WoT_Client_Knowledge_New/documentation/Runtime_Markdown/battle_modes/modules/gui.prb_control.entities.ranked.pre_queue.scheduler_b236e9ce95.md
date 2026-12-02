# gui.prb_control.entities.ranked.pre_queue.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.ranked.pre_queue.scheduler
- **Objects:** 97
- **Updated:** 2026-12-02 11:15:32

## Objects

### gui.prb_control.entities.ranked.pre_queue.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/ranked/pre_queue/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IRankedBattlesController", 
    "PeriodicScheduler", 
    "R", 
    "RankedScheduler", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController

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

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PeriodicScheduler__show", 
    "_checkControllerLeave", 
    "_checkEventEnding", 
    "_checkLeave", 
    "_doLeave", 
    "_getController", 
    "_getMessageParams", 
    "_getPrimeTimeStatus", 
    "_getResRoot", 
    "_hasConfiguredNotification", 
    "_initScheduler", 
    "_isEventEnded", 
    "_startListening", 
    "_stopListening", 
    "_updateScheduler", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._PeriodicScheduler__show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkControllerLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkEventEnding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkLeave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getMessageParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._hasConfiguredNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._initScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._isEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._updateScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RankedScheduler__rankedController", 
    "_getController", 
    "_getResRoot"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler._getResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

## Relationships

- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getPrimeTimeStatus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkLeave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._isEventEnded (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._updateScheduler (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkControllerLeave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._checkEventEnding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._hasConfiguredNotification (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._startListening (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._initScheduler (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._stopListening (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._doLeave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getResRoot (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._getMessageParams (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.PeriodicScheduler._PeriodicScheduler__show (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler - **INHERITS** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler._getResRoot (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.RankedScheduler._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.scheduler.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)