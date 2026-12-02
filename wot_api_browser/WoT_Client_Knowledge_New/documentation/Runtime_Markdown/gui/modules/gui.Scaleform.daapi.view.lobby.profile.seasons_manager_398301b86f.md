# gui.Scaleform.daapi.view.lobby.profile.seasons_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.profile.seasons_manager
- **Objects:** 119
- **Updated:** 2026-12-02 11:01:46

## Objects

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/profile/seasons_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseSeasonManager", 
    "BattleTypesDropDownItems", 
    "IRankedBattlesController", 
    "ISeasonsManager", 
    "PROFILE_DROPDOWN_KEYS", 
    "R", 
    "RankedDossierKeys", 
    "_ManagersCollection", 
    "_RankedSeasonsManager", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "makeStatisticsSeasonManagers", 
    "makeTechniqueSeasonManagers", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_addSeasonToDropDown", 
    "_getLastActiveSeason", 
    "_getSeasonsProvider", 
    "_makeSeasonsDropDown", 
    "_showSeasonsDropDown", 
    "addSeasonsDropdown", 
    "getPlayersStatsBtnEnabled", 
    "getSeason", 
    "getStats", 
    "setSeason"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._addSeasonToDropDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList, seasonID, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getLastActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getSeasonsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._makeSeasonsDropDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._showSeasonsDropDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.addSeasonsDropdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getPlayersStatsBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleTypesDropDownItems__addEntry", 
    "addByKey", 
    "addWithKeyAndLabel"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems._BattleTypesDropDownItems__addEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addWithKeyAndLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addSeasonsDropdown", 
    "getPlayersStatsBtnEnabled", 
    "getSeason", 
    "getStats", 
    "setSeason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.addSeasonsDropdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getPlayersStatsBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.PROFILE_DROPDOWN_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.R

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

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.RankedDossierKeys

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

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MANAGER_KEY", 
    "addSeasonsDropdown", 
    "clear", 
    "getPlayersStatsBtnEnabled", 
    "getSeason", 
    "getStats", 
    "onBattleTypeSwitched", 
    "setSeason", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.addSeasonsDropdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getPlayersStatsBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.onBattleTypeSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, managersMap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RankedSeasonsManager__RANKED_SEASONS_ARCHIVE", 
    "_RankedSeasonsManager__RANKED_SEASONS_ARCHIVE_10x10", 
    "_RankedSeasonsManager__hasRankedSeasonsHistory", 
    "_RankedSeasonsManager__rankedController", 
    "_addSeasonToDropDown", 
    "_getSeasonsProvider", 
    "_makeSeasonsDropDown", 
    "_showSeasonsDropDown", 
    "addSeasonsDropdown", 
    "getPlayersStatsBtnEnabled", 
    "getStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._RankedSeasonsManager__hasRankedSeasonsHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._addSeasonToDropDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList, seasonID, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._getSeasonsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._makeSeasonsDropDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._showSeasonsDropDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.addSeasonsDropdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.getPlayersStatsBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager"
}

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.makeStatisticsSeasonManagers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.seasons_manager.makeTechniqueSeasonManagers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._RankedSeasonsManager__hasRankedSeasonsHistory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._showSeasonsDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._makeSeasonsDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.getPlayersStatsBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.addSeasonsDropdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._addSeasonToDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager._getSeasonsProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._RankedSeasonsManager.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.PROFILE_DROPDOWN_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.RankedDossierKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getPlayersStatsBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.addSeasonsDropdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.onBattleTypeSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.addSeasonsDropdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager._ManagersCollection.getPlayersStatsBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems._BattleTypesDropDownItems__addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addWithKeyAndLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BattleTypesDropDownItems.addByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.ISeasonsManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getLastActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._showSeasonsDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._makeSeasonsDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getPlayersStatsBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.addSeasonsDropdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._addSeasonToDropDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager._getSeasonsProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.seasons_manager.BaseSeasonManager.getStats (Runtime class dictionary)