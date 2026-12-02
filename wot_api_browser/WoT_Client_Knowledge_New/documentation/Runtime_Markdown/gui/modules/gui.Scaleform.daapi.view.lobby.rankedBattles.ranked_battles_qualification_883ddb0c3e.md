# gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification
- **Objects:** 153
- **Updated:** 2026-12-02 11:01:50

## Objects

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/rankedBattles/ranked_battles_qualification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AccountSettings", 
    "IRankedBattlesController", 
    "IS_FIRST_ENTRY_BY_DIVISION_ID", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RankedBattlesDivisionQualificationMeta", 
    "RankedBattlesQualification", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "findFirst", 
    "g_clientUpdateManager", 
    "icons", 
    "ranked_formatters", 
    "shared_vos", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IS_FIRST_ENTRY_BY_DIVISION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isFirstEntryByDivisionId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.R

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RANKEDBATTLES_ALIASES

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setQualificationDataS", 
    "as_setQualificationEfficiencyDataS", 
    "as_setQualificationProgressS", 
    "as_setQualificationStepsDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta.as_setQualificationDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imageSrcSmall, imageSrcBig, isFirstEnter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta.as_setQualificationEfficiencyDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta.as_setQualificationProgressS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressTextSmall, progressTextBig, isCompleted, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta.as_setQualificationStepsDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RankedBattlesQualification__dossierUpdateCallBack", 
    "_RankedBattlesQualification__getQualificationRank", 
    "_RankedBattlesQualification__onRankedUpdate", 
    "_RankedBattlesQualification__rankedController", 
    "_RankedBattlesQualification__setQualificationData", 
    "_RankedBattlesQualification__setQualificationEfficiency", 
    "_RankedBattlesQualification__setQualificationProgress", 
    "_RankedBattlesQualification__setQualificationSteps", 
    "_RankedBattlesQualification__updateRankedData", 
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RankedBattlesDivisionQualificationMeta.RankedBattlesDivisionQualificationMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__dossierUpdateCallBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__getQualificationRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__onRankedUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__setQualificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__setQualificationEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, divisionsID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__setQualificationProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__setQualificationSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, divisionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__updateRankedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification - **IMPORTS** -> gui.ranked_battles.ranked_builders.shared_vos (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta.as_setQualificationStepsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta.as_setQualificationEfficiencyDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta.as_setQualificationProgressS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesDivisionQualificationMeta.as_setQualificationDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification - **IMPORTS** -> gui.ranked_battles.ranked_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **INHERITS** -> gui.Scaleform.daapi.view.meta.RankedBattlesDivisionQualificationMeta.RankedBattlesDivisionQualificationMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__updateRankedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__setQualificationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__setQualificationProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__onRankedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__dossierUpdateCallBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__setQualificationEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__getQualificationRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_qualification.RankedBattlesQualification._RankedBattlesQualification__setQualificationSteps (Runtime class dictionary)