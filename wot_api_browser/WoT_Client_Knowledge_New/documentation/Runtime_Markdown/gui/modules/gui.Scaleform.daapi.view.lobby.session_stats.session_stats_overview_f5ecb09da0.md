# gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:53

## Objects

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_overview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BATTLE_EFFICIENCY_SECTION_EXPANDED_FIELD", 
    "CACHE_SYNC_REASON", 
    "DialogButtons", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "POP_UP_CRITERIA", 
    "R", 
    "RES_ICONS", 
    "ResPureDialogBuilder", 
    "ResSimpleDialogBuilder", 
    "ResetSessionStatsProcessor", 
    "SESSION_STATS", 
    "SESSION_STATS_CONSTANTS", 
    "SESSION_STATS_PREV_BATTLE_COUNT", 
    "SESSION_STATS_SECTION", 
    "SFViewLoadParams", 
    "SessionBattleStatsView", 
    "SessionStatsOverview", 
    "SessionStatsOverviewMeta", 
    "SessionStatsSettingsController", 
    "SessionVehicleStatsView", 
    "SoundGroups", 
    "SystemMessages", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_HOF_URL_BY_TAB_ALIAS", 
    "_TABS_DATA_ORDERED", 
    "_TABS_ID", 
    "_TabData", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "dialogs", 
    "events", 
    "g_eventBus", 
    "getHofAchievementsStatisticUrl", 
    "getHofVehiclesStatisticUrl", 
    "isHofEnabled", 
    "makeTooltip", 
    "namedtuple", 
    "prbDispatcherProperty", 
    "text_styles", 
    "time", 
    "time_utils", 
    "toIntegral", 
    "viewitems", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.BATTLE_EFFICIENCY_SECTION_EXPANDED_FIELD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleEfficiencySectionExpanded

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.R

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResPureDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResPureDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResPureDialogBuilder"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResSimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResSimpleDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResSimpleDialogBuilder"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BATTLES_TAB", 
    "CURRENT_TAB", 
    "ECONOMIC_BLOCK_VIEW", 
    "ECONOMIC_BLOCK_VIEW_WITHOUT_SPENDING", 
    "ECONOMIC_BLOCK_VIEW_WITH_SPENDING", 
    "IS_NEEDED_SAVE_CURRENT_TAB", 
    "IS_NOT_NEEDED_RESET_STATS_EVERY_DAY", 
    "ONLY_ONCE_HINT_SHOWN_FIELD", 
    "SHOW_AVERAGE_DAMAGE", 
    "SHOW_AVERAGE_FRAGS", 
    "SHOW_AVERAGE_VEHICLE_LEVEL", 
    "SHOW_AVERAGE_XP", 
    "SHOW_BLOCKED_DAMAGE", 
    "SHOW_HELP_DAMAGE", 
    "SHOW_RATIO_DAMAGE", 
    "SHOW_RATIO_KILL", 
    "SHOW_SPOTTED", 
    "SHOW_SURVIVED_RATE", 
    "SHOW_WINS", 
    "SHOW_WIN_RATE", 
    "SHOW_WTR", 
    "VEHICLES_TAB", 
    "getAccountEfficiencyBlock", 
    "getCommonBlock", 
    "getEconomicBlockView", 
    "getEfficiencyBlock", 
    "getImmutableEfficiencyBlockParameters", 
    "getVehiclesEfficiencyBlock"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getAccountEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getCommonBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getEconomicBlockView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getVehiclesEfficiencyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "SESSION_BATTLE_STATS_VIEW_LINKAGE", 
    "SESSION_BATTLE_STATS_VIEW_PY_ALIAS", 
    "SESSION_STATS_OVERVIEW_PY_ALIAS", 
    "SESSION_STATS_OVERVIEW_VIEW_LINKAGE", 
    "SESSION_STATS_POPOVER", 
    "SESSION_STATS_PROPS_AVERAGE_ASSIST", 
    "SESSION_STATS_PROPS_AVERAGE_DAMAGE", 
    "SESSION_STATS_PROPS_AVERAGE_FRAGS", 
    "SESSION_STATS_PROPS_AVERAGE_VEHICLE_LEVEL", 
    "SESSION_STATS_PROPS_AVERAGE_XP", 
    "SESSION_STATS_PROPS_BLOCKED_DAMAGE", 
    "SESSION_STATS_PROPS_FREE_XP", 
    "SESSION_STATS_PROPS_HELP_DAMAGE", 
    "SESSION_STATS_PROPS_INCOME_CREDITS", 
    "SESSION_STATS_PROPS_INCOME_CRYSTAL", 
    "SESSION_STATS_PROPS_NET_CREDITS", 
    "SESSION_STATS_PROPS_NET_CRYSTAL", 
    "SESSION_STATS_PROPS_RATIO_DAMAGE", 
    "SESSION_STATS_PROPS_RATIO_KILL", 
    "SESSION_STATS_PROPS_SPOTTED", 
    "SESSION_STATS_PROPS_SURVIVED_RATIO", 
    "SESSION_STATS_PROPS_WINS", 
    "SESSION_STATS_PROPS_WIN_RATE", 
    "SESSION_STATS_PROPS_WTR", 
    "SESSION_STATS_PROPS_XP", 
    "SESSION_STATS_SETTINGS_PY_ALIAS", 
    "SESSION_STATS_SETTINGS_VIEW_LINKAGE", 
    "SESSION_VEHICLE_STATS_VIEW_LINKAGE", 
    "SESSION_VEHICLE_STATS_VIEW_PY_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS_PREV_BATTLE_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sessionStatsPrevBattleCnt

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sessionStats

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SessionBattleStatsView__makeVO", 
    "_SessionBattleStatsView__updateViewHandler", 
    "_dispose", 
    "_populate", 
    "itemsCache", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionBattleStatsViewMeta.SessionBattleStatsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView._SessionBattleStatsView__makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView._SessionBattleStatsView__updateViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView.updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_SessionStatsOverview__getButtonStates", 
    "_SessionStatsOverview__getHeaderImg", 
    "_SessionStatsOverview__getSavedTab", 
    "_SessionStatsOverview__getTitle", 
    "_SessionStatsOverview__makeInitVO", 
    "_SessionStatsOverview__onServerSettingChanged", 
    "_SessionStatsOverview__resetStats", 
    "_SessionStatsOverview__saveCurrentTab", 
    "_SessionStatsOverview__timeToClearText", 
    "_SessionStatsOverview__updateHeaderTooltip", 
    "_SessionStatsOverview__updateViewHandler", 
    "_dispose", 
    "_eventsCache", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_showHof", 
    "_showStatsResetDialog", 
    "onClickMoreBtn", 
    "onClickResetBtn", 
    "onClickSettingsBtn", 
    "onExpanded", 
    "onTabSelected", 
    "prbDispatcher", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsOverviewMeta.SessionStatsOverviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__getSavedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__makeInitVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__resetStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__saveCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__updateHeaderTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__updateViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._showHof

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.onClickMoreBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.onClickResetBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.onExpanded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "as_setButtonsStateS", 
    "as_setDataS", 
    "as_setHeaderTooltipS", 
    "onClickMoreBtn", 
    "onClickResetBtn", 
    "onClickSettingsBtn", 
    "onCounterUpdated", 
    "onExpanded", 
    "onTabSelected"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.as_setButtonsStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.as_setHeaderTooltipS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onClickMoreBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onClickResetBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onClickSettingsBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onCounterUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onExpanded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onTabSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SessionStatsSettingsController__updateSettingsCache", 
    "getDefaultSettings", 
    "getSettings", 
    "itemsCache", 
    "setCurrentTab", 
    "setDefaultSettings", 
    "setSettings", 
    "settingsCore", 
    "start", 
    "stop", 
    "validateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.getDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.setCurrentTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentTab)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.setDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.validateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_TabData(alias, linkage, tooltip, label)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "label", 
    "linkage", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _TabData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _TabData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData.alias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData.linkage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.getHofAchievementsStatisticUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.getHofVehiclesStatisticUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.isHofEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.toIntegral

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData.linkage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData.tooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData.label (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview._TabData.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.as_setButtonsStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onExpanded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onClickMoreBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onClickResetBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onTabSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onCounterUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.onClickSettingsBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverviewMeta.as_setHeaderTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResPureDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResPureDialogBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResPureDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResSimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResSimpleDialogBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResSimpleDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.ResetSessionStatsProcessor._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController._SessionStatsSettingsController__updateSettingsCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.getDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.setDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.validateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsSettingsController.setCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros.parse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros.hasMarcos (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.URLMacros._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionBattleStatsViewMeta.SessionBattleStatsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView._SessionBattleStatsView__updateViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionBattleStatsView._SessionBattleStatsView__makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> time (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionStatsOverviewMeta.SessionStatsOverviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__updateHeaderTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__resetStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.onClickMoreBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__makeInitVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.onClickResetBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._showHof (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__getSavedTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__saveCurrentTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.onExpanded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__updateViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.onTabSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__timeToClearText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__getHeaderImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__getButtonStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview.onClickSettingsBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._SessionStatsOverview__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionStatsOverview._showStatsResetDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionVehicleStatsViewMeta.SessionVehicleStatsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView._sortedVehiclesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView._SessionVehicleStatsView__updateViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.SessionVehicleStatsView._SessionVehicleStatsView__makeVO (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview - **IMPORTS** -> Event (Runtime module namespace reference)