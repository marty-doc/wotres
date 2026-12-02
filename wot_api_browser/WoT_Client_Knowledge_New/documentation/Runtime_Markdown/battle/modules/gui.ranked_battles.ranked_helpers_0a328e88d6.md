# gui.ranked_battles.ranked_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.ranked_battles.ranked_helpers
- **Objects:** 145
- **Updated:** 2026-12-02 11:15:56

## Objects

### gui.ranked_battles.ranked_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ranked_battles/ranked_helpers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ILobbyContext", 
    "IRankedBattlesController", 
    "LOBBY_SUB_LANDING_PARAM", 
    "QUALIFICATION_QUEST", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RANKED_QUEST_ID_PREFIX", 
    "RankedTokenQuestPostfix", 
    "SEASON_RATING_PARAM", 
    "_AlertMessage", 
    "_logger", 
    "backport", 
    "dependency", 
    "getBonusBattlesIncome", 
    "getBonusBattlesLabel", 
    "getBonusMultiplierLabel", 
    "getDataFromFinalTokenQuestID", 
    "getDataFromSeasonTokenQuestID", 
    "getQualificationBattlesCountFromID", 
    "getRankedBattlesInfoPageUrl", 
    "getRankedBattlesIntroPageUrl", 
    "getRankedBattlesSeasonGapUrl", 
    "getRankedBattlesSeasonRatingUrl", 
    "getRankedBattlesShopUrl", 
    "getRankedBattlesYearRatingUrl", 
    "getShieldSizeByRankSize", 
    "isFinalTokenQuest", 
    "isLeaderTokenQuest", 
    "isQualificationQuestID", 
    "isRankedQuestID", 
    "isSeasonTokenQuest", 
    "logging", 
    "makeStatTooltip", 
    "makeTooltip", 
    "namedtuple", 
    "sound_manager", 
    "stats_composer", 
    "text_styles", 
    "typing", 
    "web_season_provider", 
    "year_position_provider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.ILobbyContext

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.ranked_battles.ranked_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.ranked_battles.ranked_helpers.IRankedBattlesController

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.IRankedBattlesController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.LOBBY_SUB_LANDING_PARAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

?is_landing=

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.QUALIFICATION_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_qualification_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.RANKEDBATTLES_ALIASES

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.RANKED_QUEST_ID_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ranked

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_helpers.RankedTokenQuestPostfix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "FINAL", 
    "LEADER", 
    "SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_helpers.SEASON_RATING_PARAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

?spaID={}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers._AlertMessage

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_AlertMessage(alertType, alertStr, buttonVisible)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alertStr", 
    "alertType", 
    "buttonVisible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers._AlertMessage._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers._AlertMessage._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _AlertMessage object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers._AlertMessage._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _AlertMessage object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers._AlertMessage.alertStr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers._AlertMessage.alertType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers._AlertMessage.buttonVisible

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers._AlertMessage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers._logger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.ranked_battles.ranked_helpers.getBonusBattlesIncome

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resRoot, stepsCount, efficiencyCount, isStepsDaily)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getBonusBattlesLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusBattlesCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getBonusMultiplierLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getDataFromFinalTokenQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_helpers.getDataFromSeasonTokenQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_helpers.getQualificationBattlesCountFromID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getRankedBattlesInfoPageUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getRankedBattlesIntroPageUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getRankedBattlesSeasonGapUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getRankedBattlesSeasonRatingUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getRankedBattlesShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.ranked_battles.ranked_helpers.getRankedBattlesYearRatingUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.getShieldSizeByRankSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rankSize)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.isFinalTokenQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_helpers.isLeaderTokenQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_helpers.isQualificationQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.isRankedQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_helpers.isSeasonTokenQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_helpers.makeStatTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (statKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.ranked_battles.ranked_helpers.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> gui.ranked_battles.ranked_helpers.year_position_provider (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> gui.ranked_battles.ranked_helpers.stats_composer (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> gui.ranked_battles.ranked_helpers.web_season_provider (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.IRankedBattlesController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> gui.ranked_battles.ranked_helpers.sound_manager (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.RankedTokenQuestPostfix - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers._AlertMessage - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers._AlertMessage - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers._AlertMessage.alertType (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers._AlertMessage - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers._AlertMessage._make (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers._AlertMessage - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers._AlertMessage.buttonVisible (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers._AlertMessage - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers._AlertMessage._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers._AlertMessage - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers._AlertMessage.alertStr (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers._AlertMessage - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers._AlertMessage._asdict (Runtime class dictionary)