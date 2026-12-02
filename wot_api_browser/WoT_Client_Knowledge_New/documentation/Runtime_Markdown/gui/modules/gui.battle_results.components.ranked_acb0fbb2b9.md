# gui.battle_results.components.ranked

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_results.components.ranked
- **Objects:** 231
- **Updated:** 2026-12-02 11:04:29

## Objects

### gui.battle_results.components.ranked

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/ranked.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "CONST_CONTAINER", 
    "ENABLE_RANKED_ANIMATIONS", 
    "IRankedBattlesController", 
    "ISettingsCore", 
    "IconsAndShield", 
    "MiniSteps", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RankChangesBlock", 
    "RankedChangesInfoHelper", 
    "RankedInfoHelper", 
    "RankedResultsEnableAnimation", 
    "RankedResultsInfoHelper", 
    "RankedResultsShowWidgetAnimation", 
    "RankedResultsStateBlock", 
    "RankedResultsStatusBlock", 
    "Shield", 
    "TitleAndDescription", 
    "_RCS", 
    "_getTopsLoseIcon", 
    "_getTopsNotEffectiveIcon", 
    "_getTopsTopIcon", 
    "backport", 
    "base", 
    "dependency", 
    "getBonusBattlesIncome", 
    "namedtuple", 
    "sort_keys", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Battle Modes and Scenarios

### gui.battle_results.components.ranked.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Battle Modes and Scenarios

### gui.battle_results.components.ranked.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.ranked.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.ranked.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.ranked.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

### gui.battle_results.components.ranked.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.ranked.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.CONST_CONTAINER"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ENABLE_RANKED_ANIMATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

enableRankedAnimations

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.ranked.IRankedBattlesController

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

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components

### gui.battle_results.components.ranked.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.battle_results.components.ranked.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Battle Logic, Battle Modes and Scenarios

### gui.battle_results.components.ranked.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Crew and Skills

### gui.battle_results.components.ranked.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components

### gui.battle_results.components.ranked.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.battle_results.components.ranked.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

### gui.battle_results.components.ranked.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.battle_results.components.ranked.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.ISettingsCore"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.IconsAndShield

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

IconsAndShield(icon, shield)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "icon", 
    "shield"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.IconsAndShield._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.IconsAndShield._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new IconsAndShield object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.IconsAndShield._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new IconsAndShield object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.IconsAndShield.icon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.IconsAndShield.shield

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.IconsAndShield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.MiniSteps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STEPS_EARNED", 
    "STEPS_EARNED_BONUS", 
    "STEP_EARNED", 
    "STEP_EARNED_BONUS", 
    "STEP_LOST", 
    "STEP_NOT_CHANGED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.ranked.RANKEDBATTLES_ALIASES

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "description", 
    "descriptionIcon", 
    "icon", 
    "linkage", 
    "plateIcon", 
    "setRecord", 
    "shieldCount", 
    "shieldIcon", 
    "state", 
    "title"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.descriptionIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.linkage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.plateIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.shieldCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.shieldIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankChangesBlock.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.ranked.RankChangesBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_MINI_STEPS_ICONS", 
    "_RankedChangesInfoHelper__getRankIcon", 
    "_STATE_TO_SUBTASK", 
    "_STEPS_ICONS", 
    "_TITLE_LABEL_MAP", 
    "_getDescriptionIcon", 
    "_getLoserBounds", 
    "_getPlayerPosition", 
    "_getWinnerBounds", 
    "makeIcons", 
    "makeSubTaskState", 
    "makeTitleAndDescription", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_results.components.ranked.RankedInfoHelper"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper._RankedChangesInfoHelper__getRankIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper._getDescriptionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, stepChanges, updatedStepChanges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper._getLoserBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper._getPlayerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, allyVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper._getWinnerBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper.makeIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper.makeSubTaskState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedChangesInfoHelper.makeTitleAndDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, allyVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedChangesInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_RESOURCE_MAP", 
    "_reusable", 
    "getRankChangeStatus", 
    "rankedController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedInfoHelper.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsEnableAnimation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.ranked.RankedResultsEnableAnimation._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsEnableAnimation"
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_results.components.ranked.RankedResultsInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CHANGE_TO_ALIAS_STATE", 
    "_RankedResultsInfoHelper__getNextStandoff", 
    "_RankedResultsInfoHelper__getStepInfo", 
    "_RankedResultsInfoHelper__getStepTypeByDiff", 
    "_STATUS_LABEL_MAP", 
    "getListsData", 
    "getPlayerStandoff", 
    "getPlayersNumber", 
    "getStandoff", 
    "makeState", 
    "makeStatusLabel"
  ], 
  "bases": [
    "gui.battle_results.components.ranked.RankedInfoHelper"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getNextStandoff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, standoff, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getStepInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, stepElement, rankChanges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getStepTypeByDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, stepDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper.getListsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLoser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper.getPlayerStandoff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, position, stepChanges, updatedStepChanges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper.getPlayersNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper.getStandoff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper.makeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsInfoHelper.makeStatusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsInfoHelper"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_convert", 
    "rankedController"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation"
}

### gui.battle_results.components.ranked.RankedResultsStateBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsStateBlock._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsStateBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsStatusBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.RankedResultsStatusBlock._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.RankedResultsStatusBlock"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.Shield

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Shield(shieldCount, shieldIcon, plateIcon)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "plateIcon", 
    "shieldCount", 
    "shieldIcon"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.Shield._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.Shield._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Shield object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.Shield._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Shield object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.Shield.plateIcon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.Shield.shieldCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.Shield.shieldIcon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.Shield"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.TitleAndDescription

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TitleAndDescription(title, description, descriptionIcon)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "description", 
    "descriptionIcon", 
    "title"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.TitleAndDescription._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.TitleAndDescription._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TitleAndDescription object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.TitleAndDescription._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TitleAndDescription object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.TitleAndDescription.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.TitleAndDescription.descriptionIcon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.TitleAndDescription.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.ranked.TitleAndDescription"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked._RCS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BONUS_STEPS_EARNED", 
    "BONUS_STEP_EARNED", 
    "DIVISION_EARNED", 
    "LEAGUE_EARNED", 
    "NOTHING_CHANGED", 
    "QUAL_EARNED", 
    "QUAL_UNBURN_EARNED", 
    "RANK_EARNED", 
    "RANK_LOST", 
    "RANK_SHIELD_PROTECTED", 
    "RANK_UNBURN_PROTECTED", 
    "STEPS_EARNED", 
    "STEP_EARNED", 
    "STEP_LOST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked._getTopsLoseIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (topNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked._getTopsNotEffectiveIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (topNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Visual Effects, Entities and Components

### gui.battle_results.components.ranked._getTopsTopIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (topNumber)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.getBonusBattlesIncome

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resRoot, stepsCount, efficiencyCount, isStepsDaily)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.ranked.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_results.components.ranked.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation._convert (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.components.ranked.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.battle_results.components.ranked.IRankedBattlesController - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.battle_results.components.ranked - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.ranked.RankedResultsEnableAnimation - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsEnableAnimation - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsEnableAnimation._convert (Runtime class dictionary)
- gui.battle_results.components.ranked.RankChangesBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.description (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.plateIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.title (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.shieldCount (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.descriptionIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.state (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.shieldIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankChangesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.linkage (Runtime property descriptor)
- gui.battle_results.components.ranked.RankChangesBlock - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.RankChangesBlock.icon (Runtime property descriptor)
- gui.battle_results.components.ranked._RCS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.components.ranked.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.init (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.ISettingsCore.options (Runtime property descriptor)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_results.components.ranked.ISettingsCore - **DECLARES_METHOD** -> gui.battle_results.components.ranked.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedInfoHelper.getRankChangeStatus (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **INHERITS** -> gui.battle_results.components.ranked.RankedInfoHelper (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedChangesInfoHelper._getPlayerPosition (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedChangesInfoHelper.makeSubTaskState (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedChangesInfoHelper.makeIcons (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedChangesInfoHelper._RankedChangesInfoHelper__getRankIcon (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedChangesInfoHelper._getLoserBounds (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedChangesInfoHelper._getDescriptionIcon (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedChangesInfoHelper.makeTitleAndDescription (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedChangesInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedChangesInfoHelper._getWinnerBounds (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **INHERITS** -> gui.battle_results.components.ranked.RankedInfoHelper (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper.getStandoff (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getNextStandoff (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper.getPlayerStandoff (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper.getPlayersNumber (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper.makeState (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getStepInfo (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper.makeStatusLabel (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper.getListsData (Runtime class dictionary)
- gui.battle_results.components.ranked.RankedResultsInfoHelper - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsInfoHelper._RankedResultsInfoHelper__getStepTypeByDiff (Runtime class dictionary)
- gui.battle_results.components.ranked.Shield - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.ranked.Shield - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.Shield.plateIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.Shield - **DECLARES_METHOD** -> gui.battle_results.components.ranked.Shield._make (Runtime class dictionary)
- gui.battle_results.components.ranked.Shield - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.Shield.shieldCount (Runtime property descriptor)
- gui.battle_results.components.ranked.Shield - **DECLARES_METHOD** -> gui.battle_results.components.ranked.Shield._replace (Runtime class dictionary)
- gui.battle_results.components.ranked.Shield - **DECLARES_METHOD** -> gui.battle_results.components.ranked.Shield._asdict (Runtime class dictionary)
- gui.battle_results.components.ranked.Shield - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.Shield.shieldIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_results.components.ranked.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_results.components.ranked.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_results.components.ranked.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_results.components.ranked.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_results.components.ranked.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_results.components.ranked.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_results.components.ranked.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_results.components.ranked.MiniSteps - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsStatusBlock - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsStatusBlock - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsStatusBlock._convert (Runtime class dictionary)
- gui.battle_results.components.ranked - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.ranked.TitleAndDescription - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.ranked.TitleAndDescription - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.TitleAndDescription.title (Runtime property descriptor)
- gui.battle_results.components.ranked.TitleAndDescription - **DECLARES_METHOD** -> gui.battle_results.components.ranked.TitleAndDescription._make (Runtime class dictionary)
- gui.battle_results.components.ranked.TitleAndDescription - **DECLARES_METHOD** -> gui.battle_results.components.ranked.TitleAndDescription._replace (Runtime class dictionary)
- gui.battle_results.components.ranked.TitleAndDescription - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.TitleAndDescription.descriptionIcon (Runtime property descriptor)
- gui.battle_results.components.ranked.TitleAndDescription - **DECLARES_METHOD** -> gui.battle_results.components.ranked.TitleAndDescription._asdict (Runtime class dictionary)
- gui.battle_results.components.ranked.TitleAndDescription - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.TitleAndDescription.description (Runtime property descriptor)
- gui.battle_results.components.ranked - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.ranked.IconsAndShield - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.ranked.IconsAndShield - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.IconsAndShield.icon (Runtime property descriptor)
- gui.battle_results.components.ranked.IconsAndShield - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IconsAndShield._make (Runtime class dictionary)
- gui.battle_results.components.ranked.IconsAndShield - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IconsAndShield._replace (Runtime class dictionary)
- gui.battle_results.components.ranked.IconsAndShield - **DECLARES_METHOD** -> gui.battle_results.components.ranked.IconsAndShield._asdict (Runtime class dictionary)
- gui.battle_results.components.ranked.IconsAndShield - **DECLARES_PROPERTY** -> gui.battle_results.components.ranked.IconsAndShield.shield (Runtime property descriptor)
- gui.battle_results.components.ranked - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.components.ranked.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.convert (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.components.ranked.AccountSettings - **DECLARES_METHOD** -> gui.battle_results.components.ranked.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.battle_results.components.ranked - **IMPORTS** -> gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.components.ranked.RankedResultsStateBlock - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.ranked.RankedResultsStateBlock - **DECLARES_METHOD** -> gui.battle_results.components.ranked.RankedResultsStateBlock._convert (Runtime class dictionary)
- gui.battle_results.components.ranked - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)