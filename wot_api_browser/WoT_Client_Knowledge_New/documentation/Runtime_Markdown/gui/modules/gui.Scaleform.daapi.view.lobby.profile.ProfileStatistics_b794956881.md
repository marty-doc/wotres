# gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics
- **Objects:** 144
- **Updated:** 2026-12-02 11:01:44

## Objects

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileStatistics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ARCHIVE_SEASON_ID", 
    "BATTLE_TYPES", 
    "BattleTypesDropDownItems", 
    "EVENT_BUS_SCOPE", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "LOG_ERROR", 
    "PROFILE_DROPDOWN_KEYS", 
    "ProfileStatisticEvent", 
    "ProfileStatistics", 
    "ProfileStatisticsMeta", 
    "R", 
    "RANKEDBATTLES_CONSTS", 
    "RankedDossierKeys", 
    "_FRAME_LABELS", 
    "_packProviderType", 
    "_parseProviderType", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "getStatisticsVO", 
    "makeStatisticsSeasonManagers", 
    "text_styles"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ARCHIVE_SEASON_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ASSAULT", 
    "ASSAULT1", 
    "ASSAULT2", 
    "CLAN", 
    "COMP7", 
    "CTF", 
    "CTF_30X30", 
    "DOMINATION", 
    "DOMINATION_30X30", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_TRAINING", 
    "ESCORT", 
    "EVENT", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FORTIFICATION", 
    "HISTORICAL", 
    "NATION", 
    "NEUTRAL", 
    "RANDOM", 
    "RANKED", 
    "RANKED_10X10", 
    "RESOURCE_POINT", 
    "SQUAD", 
    "TEAM", 
    "TEAM_7X7", 
    "TRAINING", 
    "platoon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems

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

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems._BattleTypesDropDownItems__addEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems.addByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems.addWithKeyAndLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.EVENT_BUS_SCOPE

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

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController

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

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics, Sound and Audio

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.PROFILE_DROPDOWN_KEYS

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

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DISPOSE", 
    "SELECT_BATTLE_TYPE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ProfileStatistics__rankedController", 
    "_ProfileStatistics__updateStaticDropdownData", 
    "_dispose", 
    "_getNecessaryStats", 
    "_populate", 
    "_receiveFortDossier", 
    "_sendAccountData", 
    "_setInitData", 
    "_setStatisticsVO", 
    "lobbyContext", 
    "onCompletedSeasonsInfoChanged", 
    "requestDossier", 
    "setSeason", 
    "showPlayersStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._ProfileStatistics__updateStaticDropdownData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._getNecessaryStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._receiveFortDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._sendAccountData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._setInitData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._setStatisticsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics.onCompletedSeasonsInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics.requestDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics.showPlayersStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_updatePlayerStatsBtnS", 
    "getData", 
    "setSeason", 
    "showPlayersStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta.as_updatePlayerStatsBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta.showPlayersStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.R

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

**Additional Topics:** Statistics and Analytics, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.RANKEDBATTLES_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.RankedDossierKeys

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

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics._packProviderType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics._parseProviderType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.getStatisticsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesType, targetData, accountDossier, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.makeStatisticsSeasonManagers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.RankedDossierKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems._BattleTypesDropDownItems__addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems.addWithKeyAndLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.BattleTypesDropDownItems.addByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProfileStatisticsMeta.ProfileStatisticsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._setInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._ProfileStatistics__updateStaticDropdownData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics.showPlayersStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics.onCompletedSeasonsInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._sendAccountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._getNecessaryStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._setStatisticsVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics._receiveFortDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatistics.requestDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.PROFILE_DROPDOWN_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.RANKEDBATTLES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta.as_updatePlayerStatsBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta.showPlayersStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta.setSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ProfileStatisticsMeta.getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileStatistics.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)