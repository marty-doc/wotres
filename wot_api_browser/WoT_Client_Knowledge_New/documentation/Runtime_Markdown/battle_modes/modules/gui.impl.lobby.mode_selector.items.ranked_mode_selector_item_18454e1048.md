# gui.impl.lobby.mode_selector.items.ranked_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.items.ranked_mode_selector_item
- **Objects:** 110
- **Updated:** 2026-12-02 11:12:41

## Objects

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/items/ranked_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CALENDAR_ICON", 
    "IRankedBattlesController", 
    "ModeSelectorCardTypes", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRankedModel", 
    "ModeSelectorRewardID", 
    "R", 
    "RankedModeSelectorItem", 
    "UNDEFINED_LEAGUE_ID", 
    "backport", 
    "dependency", 
    "formatSeasonLeftTime", 
    "int2roman", 
    "setBattlePassState", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.CALENDAR_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

 %(calendarIcon)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController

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

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorCardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "DEFAULT", 
    "EPIC_BATTLE", 
    "FUN_RANDOM", 
    "MAPBOX", 
    "RANDOM", 
    "RANKED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorCardTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorCardTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getWidgetType", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel.getWidgetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel.widget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRewardID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRewardID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRewardID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.R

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

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_RankedModeSelectorItem__fillRankData", 
    "_RankedModeSelectorItem__fillRankedWidget", 
    "_RankedModeSelectorItem__getRankedBattlesSeasonName", 
    "_RankedModeSelectorItem__getRankedName", 
    "_RankedModeSelectorItem__getRankedNotActiveStatus", 
    "_RankedModeSelectorItem__getTimeLeft", 
    "_RankedModeSelectorItem__onGameModeUpdated", 
    "_RankedModeSelectorItem__rankedBattleController", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDisabledTooltipText", 
    "_onDisposing", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__fillRankData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__fillRankedWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__getRankedBattlesSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__getRankedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__getRankedNotActiveStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__onGameModeUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._getDisabledTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.UNDEFINED_LEAGUE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.formatSeasonLeftTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentSeason)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.setBattlePassState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemVM)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__onGameModeUpdated (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__fillRankData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__getRankedNotActiveStatus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._getDisabledTooltipText (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__getRankedBattlesSeasonName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__getRankedName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.RankedModeSelectorItem._RankedModeSelectorItem__fillRankedWidget (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorCardTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorCardTypes - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel.widget (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel.getWidgetType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRankedModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRewardID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRewardID - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.ranked_mode_selector_item.ModeSelectorRewardID._member_type_ (Runtime class dictionary)