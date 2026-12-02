# gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view
- **Objects:** 89
- **Updated:** 2026-12-02 11:01:49

## Objects

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/rankedBattles/postbattle_ranked_awards_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IRankedBattlesController", 
    "PostbattleRankedAwardsView", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RANKED_OVERLAY_SOUND_SPACE", 
    "RankedBattlesAwardsViewMeta", 
    "SoundGroups", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getVOsSequence"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_PostbattleRankedAwardsView__awardsSequence", 
    "_PostbattleRankedAwardsView__close", 
    "_PostbattleRankedAwardsView__rankedController", 
    "_PostbattleRankedAwardsView__rankedInfo", 
    "_dispose", 
    "_populate", 
    "closeView", 
    "onSoundTrigger"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RankedBattlesAwardsViewMeta.RankedBattlesAwardsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView._PostbattleRankedAwardsView__close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView.onSoundTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.R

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RANKEDBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RANKED_OVERLAY_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "closeView", 
    "onSoundTrigger"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta.onSoundTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.getVOsSequence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (awardBlocks, ranks, rankedInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta.onSoundTrigger (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.RankedBattlesAwardsViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.RankedBattlesAwardsViewMeta.RankedBattlesAwardsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView._PostbattleRankedAwardsView__close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view.PostbattleRankedAwardsView.onSoundTrigger (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.postbattle_ranked_awards_view - **IMPORTS** -> SoundGroups (Runtime module namespace reference)