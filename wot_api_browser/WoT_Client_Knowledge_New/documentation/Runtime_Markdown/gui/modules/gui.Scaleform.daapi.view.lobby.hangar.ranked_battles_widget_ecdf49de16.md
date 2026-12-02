# gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget
- **Objects:** 192
- **Updated:** 2026-12-02 11:01:31

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ranked_battles_widget.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AccountSettings", 
    "ENABLE_RANKED_ANIMATIONS", 
    "IRankedBattlesController", 
    "RANKEDBATTLES_ALIASES", 
    "RANKEDBATTLES_CONSTS", 
    "RankedBattleResultsWidget", 
    "RankedBattlesHangarWidget", 
    "RankedBattlesHangarWidgetMeta", 
    "SoundGroups", 
    "StateBlock", 
    "UNDEFINED_LEAGUE_ID", 
    "WidgetPreferences", 
    "_RankedWidgetSoundManager", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getLeagueAdditionalVOs", 
    "getQualAddVOs", 
    "getVOsSequence", 
    "logging", 
    "lrange"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.ENABLE_RANKED_ANIMATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

enableRankedAnimations

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController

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

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RANKEDBATTLES_ALIASES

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

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RANKEDBATTLES_CONSTS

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

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_RankedBattleResultsWidget__extendWithLeagueStatesSequence", 
    "_RankedBattleResultsWidget__extendWithQualificationStatesSequence", 
    "_buildStatesSequence", 
    "_dispose", 
    "_hasAdditionalRankInfo", 
    "_isAnimationEnabled", 
    "_isHuge", 
    "_soundCallerType", 
    "_soundMgr", 
    "_update", 
    "onAnimationFinished", 
    "onSoundTrigger", 
    "onWidgetClick", 
    "rankedController", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RankedBattlesHangarWidgetMeta.RankedBattlesHangarWidgetMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._RankedBattleResultsWidget__extendWithLeagueStatesSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statesSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._RankedBattleResultsWidget__extendWithQualificationStatesSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statesSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._buildStatesSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastRankID, currentRankID, maxRankID, ranks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._hasAdditionalRankInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._isAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._isHuge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget.onAnimationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget.onSoundTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget.onWidgetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankedBattlesHangarWidget__dossierUpdateCallBack", 
    "_dispose", 
    "_hasAdditionalRankInfo", 
    "_isAnimationEnabled", 
    "_isHuge", 
    "_populate", 
    "_update", 
    "onAnimationFinished", 
    "onWidgetClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._RankedBattlesHangarWidget__dossierUpdateCallBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._hasAdditionalRankInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._isAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._isHuge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget.onAnimationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget.onWidgetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setBonusBattlesLabelS", 
    "as_setDataS", 
    "onAnimationFinished", 
    "onSoundTrigger", 
    "onWidgetClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.as_setBonusBattlesLabelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.onAnimationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.onSoundTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.onWidgetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StateBlock(state, lastID, currentID, additionalVOs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "additionalVOs", 
    "currentID", 
    "lastID", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StateBlock object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StateBlock object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock.additionalVOs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock.currentID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock.lastID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.UNDEFINED_LEAGUE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WidgetPreferences(isAnimationEnabled, isHuge, hasAdditionalRankInfo)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hasAdditionalRankInfo", 
    "isAnimationEnabled", 
    "isHuge"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WidgetPreferences object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WidgetPreferences object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences.hasAdditionalRankInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences.isAnimationEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences.isHuge

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CALLER", 
    "_RankedWidgetSoundManager__callerBlocked", 
    "playInstantSound", 
    "switchHangarLock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager.CALLER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager._RankedWidgetSoundManager__callerBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, caller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager.playInstantSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, caller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager.switchHangarLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._logger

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

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.getLeagueAdditionalVOs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.getQualAddVOs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesInQualification, totalQualificationBattles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.getVOsSequence

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (preferences, stateBlocks, ranks)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **INHERITS** -> gui.Scaleform.daapi.view.meta.RankedBattlesHangarWidgetMeta.RankedBattlesHangarWidgetMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._hasAdditionalRankInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._RankedBattleResultsWidget__extendWithQualificationStatesSequence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget.onWidgetClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget.onSoundTrigger (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget.onAnimationFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._isAnimationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._buildStatesSequence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._RankedBattleResultsWidget__extendWithLeagueStatesSequence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget._isHuge (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager.switchHangarLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager._RankedWidgetSoundManager__callerBlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager.CALLER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget._RankedWidgetSoundManager.playInstantSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.onWidgetClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.as_setBonusBattlesLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.onAnimationFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.onSoundTrigger (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidgetMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences.isHuge (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences.hasAdditionalRankInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences.isAnimationEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.WidgetPreferences._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock.currentID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock.additionalVOs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.StateBlock.lastID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RANKEDBATTLES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattleResultsWidget (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._RankedBattlesHangarWidget__dossierUpdateCallBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget.onAnimationFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._hasAdditionalRankInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._isAnimationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget.onWidgetClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ranked_battles_widget.RankedBattlesHangarWidget._isHuge (Runtime class dictionary)