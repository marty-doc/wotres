# gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards
- **Objects:** 162
- **Updated:** 2026-12-02 11:01:51

## Objects

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/rankedBattles/ranked_qualification_rewards.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "IRankedBattlesController", 
    "InjectComponentAdaptor", 
    "OrderedDict", 
    "R", 
    "RankedQualificationRewards", 
    "RankedQualificationRewardsBattleBonusModel", 
    "RankedQualificationRewardsView", 
    "RankedQualificationRewardsViewModel", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ZERO_RANK_ID", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "first", 
    "packBonusModelAndTooltipData"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getBattlesCount", 
    "getBonuses", 
    "getBonusesType", 
    "setBattlesCount", 
    "setBonuses"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.setBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_RankedQualificationRewardsView__currentBattles", 
    "_RankedQualificationRewardsView__quests", 
    "_RankedQualificationRewardsView__rankedController", 
    "_RankedQualificationRewardsView__tooltipItems", 
    "_RankedQualificationRewardsView__totalBattles", 
    "_RankedQualificationRewardsView__update", 
    "_RankedQualificationRewardsView__updateData", 
    "_RankedQualificationRewardsView__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBattleBonuses", 
    "getBattleBonusesType", 
    "getCurrentProgress", 
    "getTotalProgress", 
    "setBattleBonuses", 
    "setCurrentProgress", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getBattleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getBattleBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setBattleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ZERO_RANK_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

## Relationships

- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsView._RankedQualificationRewardsView__updateViewModel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.setBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBonusesType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsBattleBonusModel.setBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewards._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getBattleBonusesType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setTotalProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.setBattleBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getBattleBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel.getTotalProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.RankedQualificationRewardsViewModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_qualification_rewards.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)