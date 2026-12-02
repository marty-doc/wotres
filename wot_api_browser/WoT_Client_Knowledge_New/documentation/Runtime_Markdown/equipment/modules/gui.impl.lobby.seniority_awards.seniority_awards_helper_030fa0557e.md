# gui.impl.lobby.seniority_awards.seniority_awards_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.seniority_awards.seniority_awards_helper
- **Objects:** 165
- **Updated:** 2026-12-02 11:13:14

## Objects

### gui.impl.lobby.seniority_awards.seniority_awards_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/seniority_awards/seniority_awards_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "CompensationTooltipContent", 
    "DEF_COMPENSATION_PRESENTERS", 
    "GameEvent", 
    "ISeniorityAwardsController", 
    "ISettingsCore", 
    "LootBoxCompensationTooltipModel", 
    "LootBoxViewEvents", 
    "NotificationPriorityLevel", 
    "R", 
    "SeniorityAwards", 
    "SeniorityAwardsStorageKeys", 
    "SystemMessages", 
    "VehicleCompensationTooltipContent", 
    "ViewFlags", 
    "_closeLootBoxWindows", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "fireCloseToHangar", 
    "formatRewardCategoryForUI", 
    "g_eventBus", 
    "getLootboxRendererModelPresenter", 
    "getRewardCategoryForUI", 
    "getRewardRendererModelPresenter", 
    "getRewardTooltipContent", 
    "getVehicleCD", 
    "isSeniorityAwardsSystemNotificationShowed", 
    "isWelcomeScreenNeeded", 
    "logging", 
    "markWelcomeScreenShown", 
    "playSound", 
    "setSeniorityAwardEventStateSetting", 
    "setSeniorityAwardsServerSetting", 
    "showRestrictedSysMessage", 
    "showVehicleSelectionMultipleTokensError", 
    "showVehicleSelectionTimeoutError"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.seniority_awards.seniority_awards_helper.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getCountBefore", 
    "getIconAfter", 
    "getIconBefore", 
    "getLabelAfter", 
    "getLabelBefore", 
    "getTooltipType", 
    "setBonusName", 
    "setCountBefore", 
    "setIconAfter", 
    "setIconBefore", 
    "setLabelAfter", 
    "setLabelBefore", 
    "setTooltipType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getCountBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getIconAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getIconBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getLabelAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getLabelBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setCountBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setIconAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setIconBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setLabelAfter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setLabelBefore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxViewEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BENGAL_FIRE_OFF", 
    "ENTRY_VIEW_ENTER", 
    "ENTRY_VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_awards_helper.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.seniority_awards.seniority_awards_helper.SeniorityAwards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_WELCOME_SCREEN_SHOWN", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.SeniorityAwardsStorageKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "SENIORITY_AWARDS_ON_PAUSE_NOTIFICATION_SHOWED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags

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

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags"
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper._closeLootBoxWindows

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.impl.lobby.seniority_awards.seniority_awards_helper._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.seniority_awards.seniority_awards_helper.fireCloseToHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.seniority_awards.seniority_awards_helper.formatRewardCategoryForUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (category, testGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getLootboxRendererModelPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reward)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getRewardCategoryForUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getRewardRendererModelPresenter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getRewardTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.seniority_awards.seniority_awards_helper.getVehicleCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.isSeniorityAwardsSystemNotificationShowed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.seniority_awards.seniority_awards_helper.isWelcomeScreenNeeded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.markWelcomeScreenShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.setSeniorityAwardEventStateSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.setSeniorityAwardsServerSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.showRestrictedSysMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.seniority_awards.seniority_awards_helper.showVehicleSelectionMultipleTokensError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.seniority_awards.seniority_awards_helper.showVehicleSelectionTimeoutError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Timers and Scheduling, Vehicles

## Relationships

- gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.SeniorityAwards - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.SeniorityAwardsStorageKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.CompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxViewEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent - **INHERITS** -> gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.VehicleCompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setLabelAfter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setIconBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getBonusName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setIconAfter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setLabelBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getIconBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setTooltipType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setBonusName (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getIconAfter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getLabelBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.setCountBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getCountBefore (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getTooltipType (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.seniority_awards.seniority_awards_helper.LootBoxCompensationTooltipModel.getLabelAfter (Runtime class dictionary)