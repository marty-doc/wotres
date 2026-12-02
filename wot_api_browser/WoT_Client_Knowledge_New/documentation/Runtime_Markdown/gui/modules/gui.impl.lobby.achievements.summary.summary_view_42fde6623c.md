# gui.impl.lobby.achievements.summary.summary_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.achievements.summary.summary_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:10:28

## Objects

### gui.impl.lobby.achievements.summary.summary_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/achievements/summary/summary_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "ACHIEVEMENTS_VISITED", 
    "ACHIEVEMENT_SECTION", 
    "AccountSettings", 
    "AchievementsLayoutStates", 
    "AnimatedDogTagGradeTooltip", 
    "BackgroundModel", 
    "BattlesKPITooltip", 
    "ClanInfo", 
    "ComponentViewType", 
    "Configs", 
    "DogTagComposerClient", 
    "EVENT_BUS_SCOPE", 
    "EditState", 
    "EditingTooltip", 
    "EmblemSize", 
    "IAchievements20Controller", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWotPlusController", 
    "KPITooltip", 
    "KPITypes", 
    "PlayerDogTag", 
    "R", 
    "RibbonModel", 
    "ServiceRecordAssetManager", 
    "StatisticItemModel", 
    "SubModelPresenter", 
    "SummaryView", 
    "SummaryViewModel", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "WOTPRMainTooltip", 
    "WTRInfoTooltip", 
    "WTRMainTooltip", 
    "WTRStageChecker", 
    "Waiting", 
    "_CDN_SYNC_TIMEOUT", 
    "_STATISTIC_LIST_ORDER", 
    "_logger", 
    "adisp_process", 
    "backport", 
    "componentConfigAdapter", 
    "convertDbIdsToAchievements", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "dumpDossier", 
    "events", 
    "fillAchievementModel", 
    "formatPercent", 
    "g_playerEvents", 
    "getClanEmblemURL", 
    "getClanRoleString", 
    "getFormattedValue", 
    "getMasteryStatistic", 
    "getNormalizedValue", 
    "getProfileCommonInfo", 
    "getRating", 
    "isEditingEnabled", 
    "isLayoutEnabled", 
    "isRareAchievement", 
    "isSummaryEnabled", 
    "isWTREnabled", 
    "logging", 
    "replaceNoneKwargsModel", 
    "server_settings", 
    "showAchievementCustomisationEditView", 
    "showAchievementEditView", 
    "showClanProfileWindow", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.ACHIEVEMENTS_VISITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

achievementsVisited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.ACHIEVEMENT_SECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, Vehicles

### gui.impl.lobby.achievements.summary.summary_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.AchievementsLayoutStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AUTO", 
    "MANUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.AchievementsLayoutStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AchievementsLayoutStates"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AnimatedDogTagGradeTooltip__achievementsController", 
    "_AnimatedDogTagGradeTooltip__getRequiredAchievement", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip._AnimatedDogTagGradeTooltip__getRequiredAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backgroundId, engravingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getImage", 
    "getLabel", 
    "setId", 
    "setImage", 
    "setLabel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BackgroundModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattlesKPITooltip__itemsCache", 
    "_BattlesKPITooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getClanAbbrev", 
    "getClanName", 
    "getJoiningTime", 
    "getMembersFlags"
  ], 
  "bases": [
    "gui.clans.clan_cache.ClanInfo"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getClanName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getJoiningTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getMembersFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ClanInfo"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.ComponentViewType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.summary.summary_view.ComponentViewType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ComponentViewType"
}

### gui.impl.lobby.achievements.summary.summary_view.ComponentViewType.getTabIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.ComponentViewType"
}

### gui.impl.lobby.achievements.summary.summary_view.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Configs"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "MAX_NAME_LENGTH", 
    "getAnimationSrc", 
    "getBottomPlateImage", 
    "getComponentDescription", 
    "getComponentImage", 
    "getComponentImageFullPath", 
    "getComponentTitle", 
    "getComponentTitleRes", 
    "getComponentType", 
    "getDefaultBackgroundImageFullPath", 
    "getPurposeGroupRes", 
    "getPurposeRes", 
    "getPurposeTooltipRes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getAnimationSrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (animation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

**Additional Topics:** Animation, Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getBottomPlateImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (backgroundId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentImageFullPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentTitleRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getDefaultBackgroundImageFullPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeGroupRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purposeGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purpose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeTooltipRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (purposeGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EditState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AVAILABLE", 
    "DISABLED", 
    "NOT_ENOUGH_ACHIEVEMENTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EditState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_EditingTooltip__getTooltipType", 
    "_EditingTooltip__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._EditingTooltip__getTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditingTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditingTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditingTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EditingTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EditingTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EmblemSize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "SIZE_128", 
    "SIZE_16", 
    "SIZE_256", 
    "SIZE_32", 
    "SIZE_64", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.EmblemSize._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.EmblemSize"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "getAchievementEditingEnabledStatus", 
    "getAchievementsTabCounter", 
    "getFirstEntryStatus", 
    "getInitialBattleCount", 
    "getMaxWtrPoints", 
    "getMedalAddedStatus", 
    "getMedalCountInfo", 
    "getPrevAchievementsList", 
    "getRatingCalculatedStatus", 
    "getRatingChangedStatus", 
    "getWtrPrevPoints", 
    "getWtrPrevPointsNotification", 
    "getWtrPrevRank", 
    "getWtrPrevSubRank", 
    "onRankDecrease", 
    "onRankIncrease", 
    "onSummaryPageVisited", 
    "onUpdate", 
    "setAchievementEditingEnabledStatus", 
    "setFirstEntryStatus", 
    "setInitialBattleCount", 
    "setMaxWtrPoints", 
    "setMedalAddedStatus", 
    "setMedalCountInfo", 
    "setPrevAchievementsList", 
    "setRatingCalculatedStatus", 
    "setRatingChangedStatus", 
    "setWtrPrevPoints", 
    "setWtrPrevPointsNotification", 
    "setWtrPrevRank", 
    "setWtrPrevSubRank", 
    "showEditAvailable", 
    "showNewSummaryEnabled", 
    "showRankedComplete", 
    "showRatingChanged", 
    "showRatingUpgrade"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getAchievementEditingEnabledStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getAchievementsTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getFirstEntryStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getInitialBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMaxWtrPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMedalAddedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMedalCountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getPrevAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getRatingCalculatedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getRatingChangedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevPointsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.onSummaryPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setAchievementEditingEnabledStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setFirstEntryStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setInitialBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMaxWtrPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMedalAddedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMedalCountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setPrevAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setRatingCalculatedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setRatingChangedStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevPointsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevSubRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showEditAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showNewSummaryEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRankedComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRatingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRatingUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_KPITooltip__getStats", 
    "_KPITooltip__getVehicleInfo", 
    "_KPITooltip__itemsCache", 
    "_KPITooltip__kpiType", 
    "_KPITooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip._KPITooltip__getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kpiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip._KPITooltip__getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.KPITooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.KPITypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ASSISTANCE", 
    "BATTLES", 
    "BLOCKED", 
    "DAMAGE", 
    "DESTROYED", 
    "EXPERIENCE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.KPITypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.KPITypes"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dtDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.getComponentByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag"
}

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.getComponentIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag"
}

### gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getId", 
    "getImage", 
    "setIcon", 
    "setId", 
    "setImage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.RibbonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalValue", 
    "getMainValue", 
    "getType", 
    "setAdditionalValue", 
    "setMainValue", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getAdditionalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getMainValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setAdditionalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setMainValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "_SummaryView__achvmntCtrl", 
    "_SummaryView__dossier", 
    "_SummaryView__dossierResyncHandler", 
    "_SummaryView__fillDogTagModel", 
    "_SummaryView__fillStatistic", 
    "_SummaryView__getAchievementsBackportTooltipData", 
    "_SummaryView__getAchievementsStats", 
    "_SummaryView__getDogTagBackportTooltipData", 
    "_SummaryView__getEditState", 
    "_SummaryView__getPrevStates", 
    "_SummaryView__getSignificantAchievementsList", 
    "_SummaryView__getStatistic", 
    "_SummaryView__isOtherPlayer", 
    "_SummaryView__itemsCache", 
    "_SummaryView__lobbyContext", 
    "_SummaryView__onAchievementLayoutChanged", 
    "_SummaryView__onAchievementsSettings", 
    "_SummaryView__onEditViewClose", 
    "_SummaryView__onRenewableSubscriptionStatusChanged", 
    "_SummaryView__onServerSettingsChanged", 
    "_SummaryView__openClanStatistic", 
    "_SummaryView__prevRatingRank", 
    "_SummaryView__prevRatingSubRank", 
    "_SummaryView__setPrevAchievementList", 
    "_SummaryView__setPrevStates", 
    "_SummaryView__showNotification", 
    "_SummaryView__uniqueAwardsCount", 
    "_SummaryView__updateClanInfo", 
    "_SummaryView__updateCustomizationsOptions", 
    "_SummaryView__updateCustomizationsVisuals", 
    "_SummaryView__updatePage", 
    "_SummaryView__updateRating", 
    "_SummaryView__updateSettings", 
    "_SummaryView__updateSignificantAchievements", 
    "_SummaryView__updateUserInfo", 
    "_SummaryView__userId", 
    "_getCustomizationData", 
    "_getEvents", 
    "_getListeners", 
    "_onSetIsInCustomizationMode", 
    "_wotPlusCtrl", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__dossierResyncHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__fillDogTagModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__fillStatistic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getAchievementsBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getAchievementsStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getDogTagBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getEditState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getPrevStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getSignificantAchievementsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getStatistic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__isOtherPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onAchievementLayoutChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onAchievementsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onEditViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onRenewableSubscriptionStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__openClanStatistic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__setPrevAchievementList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__setPrevStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__showNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateCustomizationsOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateCustomizationsVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updatePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateSignificantAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateUserInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._getCustomizationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView._onSetIsInCustomizationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "_initialize", 
    "background", 
    "backgroundDraft", 
    "getAchievementRibbonLength", 
    "getBackgroundDraftType", 
    "getBackgroundOptions", 
    "getBackgroundOptionsType", 
    "getBackgroundType", 
    "getBattlesLeftCount", 
    "getCurrentMastery", 
    "getCurrentRatingRank", 
    "getCurrentRatingSubRank", 
    "getCustomizationButtonTooltip", 
    "getEditState", 
    "getIsCustomizationButtonEnabled", 
    "getIsCustomizationButtonVisible", 
    "getIsEditOpened", 
    "getIsInCustomizationMode", 
    "getIsOtherPlayer", 
    "getIsSuccessfullyEdited", 
    "getIsSummaryEnabled", 
    "getIsWTREnabled", 
    "getLastVisitDate", 
    "getLastVisitTime", 
    "getNumberOfUniqueAwards", 
    "getOtherPlayerInfoType", 
    "getPersonalScore", 
    "getPrevCurrentRatingRank", 
    "getPrevCurrentRatingSubRank", 
    "getPrevPersonalScore", 
    "getRegistrationDate", 
    "getRequiredNumberOfBattles", 
    "getRibbonDraftType", 
    "getRibbonOptions", 
    "getRibbonOptionsType", 
    "getRibbonType", 
    "getSignificantAchievements", 
    "getSignificantAchievementsType", 
    "getStatistic", 
    "getStatisticType", 
    "getTotalAwards", 
    "getTotalMastery", 
    "onAchievementsSettings", 
    "onCustomizationConfirmed", 
    "onCustomizationDiscard", 
    "onSetBackgroundDraft", 
    "onSetIsInCustomizationMode", 
    "onSetRibbonDraft", 
    "otherPlayerInfo", 
    "ribbon", 
    "ribbonDraft", 
    "setAchievementRibbonLength", 
    "setBackgroundOptions", 
    "setBattlesLeftCount", 
    "setCurrentMastery", 
    "setCurrentRatingRank", 
    "setCurrentRatingSubRank", 
    "setCustomizationButtonTooltip", 
    "setEditState", 
    "setIsCustomizationButtonEnabled", 
    "setIsCustomizationButtonVisible", 
    "setIsEditOpened", 
    "setIsInCustomizationMode", 
    "setIsOtherPlayer", 
    "setIsSuccessfullyEdited", 
    "setIsSummaryEnabled", 
    "setIsWTREnabled", 
    "setLastVisitDate", 
    "setLastVisitTime", 
    "setNumberOfUniqueAwards", 
    "setPersonalScore", 
    "setPrevCurrentRatingRank", 
    "setPrevCurrentRatingSubRank", 
    "setPrevPersonalScore", 
    "setRegistrationDate", 
    "setRequiredNumberOfBattles", 
    "setRibbonOptions", 
    "setSignificantAchievements", 
    "setStatistic", 
    "setTotalAwards", 
    "setTotalMastery"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.backgroundDraft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsOtherPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getStatistic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.ribbonDraft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setAchievementRibbonLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setBackgroundOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setEditState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsEditOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsInCustomizationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsOtherPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPersonalScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.TooltipData"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.WOTPRMainTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.WTRInfoTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WTRMainTooltip__fillRanks", 
    "_WTRMainTooltip__itemsCache", 
    "_WTRMainTooltip__lobbyContext", 
    "_WTRMainTooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip._WTRMainTooltip__fillRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, stages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_flatStages", 
    "_stagesRatingsCache", 
    "getStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker.getStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wtr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.summary.summary_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view._CDN_SYNC_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.achievements.summary.summary_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### gui.impl.lobby.achievements.summary.summary_view.convertDbIdsToAchievements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.impl.lobby.achievements.summary.summary_view.dumpDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.fillAchievementModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.formatPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.getClanEmblemURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanDbID, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.getClanRoleString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.getFormattedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.getMasteryStatistic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.getNormalizedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.getProfileCommonInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.getRating

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.isEditingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.isLayoutEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.isRareAchievement

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (achievement)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.isSummaryEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.isWTREnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.showAchievementCustomisationEditView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.showAchievementEditView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.summary.summary_view.showClanProfileWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanDbID, clanAbbrev)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.achievements.summary.summary_view.AchievementsLayoutStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.AchievementsLayoutStates - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AchievementsLayoutStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.KPITooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.KPITooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.KPITooltip._KPITooltip__getVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.KPITooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.KPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.KPITooltip._KPITooltip__getStats (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.WOTPRMainTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.WTRStageChecker.getStage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeGroupRes (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getDefaultBackgroundImageFullPath (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeTooltipRes (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentTitleRes (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getBottomPlateImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentTitle (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getPurposeRes (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getAnimationSrc (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentImageFullPath (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.DogTagComposerClient.getComponentDescription (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.EditState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.EditState - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.EditState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip._WTRMainTooltip__fillRanks (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.WTRMainTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.BattlesKPITooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.achievements.summary.summary_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip._AnimatedDogTagGradeTooltip__getRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AnimatedDogTagGradeTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._getListeners (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._onSetIsInCustomizationMode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onAchievementsSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateUserInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateCustomizationsOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._getCustomizationData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__showNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getPrevStates (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__isOtherPlayer (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__fillDogTagModel (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getAchievementsBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onAchievementLayoutChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onRenewableSubscriptionStatusChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__openClanStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateSignificantAchievements (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateCustomizationsVisuals (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__setPrevStates (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView.finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__setPrevAchievementList (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__dossierResyncHandler (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._getEvents (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__onEditViewClose (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView.initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getAchievementsStats (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getEditState (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updatePage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__fillStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getSignificantAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__getDogTagBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryView - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryView._SummaryView__updateRating (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.RibbonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getId (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setId (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.RibbonModel.getImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.RibbonModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.RibbonModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMedalAddedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getAchievementsTabCounter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRatingUpgrade (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setAchievementEditingEnabledStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevPointsNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getRatingChangedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevPointsNotification (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getInitialBattleCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRatingChanged (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getWtrPrevSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.onSummaryPageVisited (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMedalAddedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getPrevAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getRatingCalculatedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showRankedComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setRatingChangedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setInitialBattleCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showNewSummaryEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setPrevAchievementsList (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMaxWtrPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMedalCountInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setRatingCalculatedStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setFirstEntryStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getAchievementEditingEnabledStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.showEditAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getMedalCountInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setMaxWtrPoints (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.setWtrPrevRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IAchievements20Controller.getFirstEntryStatus (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.getComponentByType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.fromDict (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.toDict (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.PlayerDogTag.getComponentIter (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.Configs - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.Configs._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.EditingTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.EditingTooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.EditingTooltip._EditingTooltip__getTooltipType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.WTRInfoTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ComponentViewType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ComponentViewType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ComponentViewType - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getAdditionalValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setAdditionalValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.getMainValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setMainValue (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.StatisticItemModel.setType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.EmblemSize - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.EmblemSize - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.EmblemSize._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo - **INHERITS** -> gui.clans.clan_cache.ClanInfo (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getClanName (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getMembersFlags (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ClanInfo - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ClanInfo.getJoiningTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.BackgroundModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setLabel (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getId (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getLabel (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.setId (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.BackgroundModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.BackgroundModel.getImage (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.KPITypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.KPITypes - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.KPITypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsOtherPlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.backgroundDraft (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsOtherPlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPersonalScore (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setBackgroundOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsEditOpened (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.ribbonDraft (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setAchievementRibbonLength (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setEditState (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsInCustomizationMode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCustomizationButtonTooltip (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRequiredNumberOfBattles (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getStatisticType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setNumberOfUniqueAwards (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setLastVisitDate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonDraftType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getSignificantAchievementsType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentRatingRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.background (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getOtherPlayerInfoType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getTotalMastery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getEditState (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setLastVisitTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.otherPlayerInfo (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRegistrationDate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCustomizationButtonTooltip (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setBattlesLeftCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevPersonalScore (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsSummaryEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsInCustomizationMode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getSignificantAchievements (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setTotalAwards (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setTotalMastery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setStatistic (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsSuccessfullyEdited (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsCustomizationButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsWTREnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentMastery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsCustomizationButtonVisible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRequiredNumberOfBattles (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevPersonalScore (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsSummaryEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsCustomizationButtonVisible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentRatingRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getAchievementRibbonLength (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundDraftType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundOptionsType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentRatingSubRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.ribbon (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getLastVisitTime (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getTotalAwards (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getCurrentMastery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getNumberOfUniqueAwards (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPersonalScore (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBackgroundOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonOptionsType (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRibbonOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsCustomizationButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getPrevCurrentRatingRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsSuccessfullyEdited (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setIsWTREnabled (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setRibbonOptions (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setPrevCurrentRatingRank (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getBattlesLeftCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getLastVisitDate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getRegistrationDate (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.setSignificantAchievements (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.SummaryViewModel.getIsEditOpened (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getRibbon (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.sync (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.isUsingOfflineMode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager._onSyncFinished (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.init (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.isSyncing (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getDownloadedRibbons (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ServiceRecordAssetManager.getBackground (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.achievements.summary.summary_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.achievements.summary.summary_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)