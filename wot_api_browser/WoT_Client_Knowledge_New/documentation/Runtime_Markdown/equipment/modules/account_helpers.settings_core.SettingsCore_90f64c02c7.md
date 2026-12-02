# account_helpers.settings_core.SettingsCore

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.settings_core.SettingsCore
- **Objects:** 258
- **Updated:** 2026-12-02 10:57:16

## Objects

### account_helpers.settings_core.SettingsCore

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/settings_core/SettingsCore.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountSettings", 
    "ArmorFlashlight", 
    "BigWorld", 
    "CONTOUR", 
    "Event", 
    "ILobbyContext", 
    "ISettingsCore", 
    "InterfaceScaleManager", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "SETTINGS", 
    "SETTINGS_SECTIONS", 
    "SPGAim", 
    "ServerSettingsManager", 
    "SettingsCore", 
    "_getStunSwitch", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_playerEvents", 
    "viewitems"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ArmorFlashlight

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COLOR_SCHEMA", 
    "ENABLED", 
    "FILL", 
    "OPACITY", 
    "RESOLUTION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Armor and Protection, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.CONTOUR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CONTOUR_IMPENETRABLE_ZONE", 
    "CONTOUR_PENETRABLE_ZONE", 
    "ENHANCED_CONTOUR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext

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

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Resources and Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text, Resources and Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ILobbyContext"
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "changeScale", 
    "connectionMgr", 
    "fini", 
    "get", 
    "getIndex", 
    "getScaleByIndex", 
    "getScaleOptions", 
    "init", 
    "onScaleChanged", 
    "onScaleExactlyChanged", 
    "onSettingsChanged", 
    "scaleChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.changeScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.getScaleByIndex

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.getScaleOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.onScaleChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.onScaleExactlyChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.InterfaceScaleManager.scaleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.InterfaceScaleManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SETTINGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 820, 
  "attribute_names": [
    "AIM_ARMORFLASHLIGHT_COLORSCHEMAS", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_ENABLED_LABEL", 
    "AIM_ARMORFLASHLIGHT_ENABLED_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_ENABLED_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_FILL_LABEL", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN1", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN2", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN3", 
    "AIM_ARMORFLASHLIGHT_OPACITY", 
    "AIM_ARMORFLASHLIGHT_PERFORMANCEIMPACT", 
    "AIM_ARMORFLASHLIGHT_RESOLUTIONSCALING", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_HIGH", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_LOW", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_MEDIUM", 
    "AIM_CASSETTE", 
    "AIM_CENTRALTAG", 
    "AIM_CENTRALTAG_TYPE0", 
    "AIM_CENTRALTAG_TYPE1", 
    "AIM_CENTRALTAG_TYPE10", 
    "AIM_CENTRALTAG_TYPE11", 
    "AIM_CENTRALTAG_TYPE12", 
    "AIM_CENTRALTAG_TYPE13", 
    "AIM_CENTRALTAG_TYPE2", 
    "AIM_CENTRALTAG_TYPE3", 
    "AIM_CENTRALTAG_TYPE4", 
    "AIM_CENTRALTAG_TYPE5", 
    "AIM_CENTRALTAG_TYPE6", 
    "AIM_CENTRALTAG_TYPE7", 
    "AIM_CENTRALTAG_TYPE8", 
    "AIM_CENTRALTAG_TYPE9", 
    "AIM_CONDITION", 
    "AIM_GUNTAG", 
    "AIM_GUNTAG_TYPE0", 
    "AIM_GUNTAG_TYPE1", 
    "AIM_GUNTAG_TYPE10", 
    "AIM_GUNTAG_TYPE11", 
    "AIM_GUNTAG_TYPE12", 
    "AIM_GUNTAG_TYPE13", 
    "AIM_GUNTAG_TYPE14", 
    "AIM_GUNTAG_TYPE2", 
    "AIM_GUNTAG_TYPE3", 
    "AIM_GUNTAG_TYPE4", 
    "AIM_GUNTAG_TYPE5", 
    "AIM_GUNTAG_TYPE6", 
    "AIM_GUNTAG_TYPE7", 
    "AIM_GUNTAG_TYPE8", 
    "AIM_GUNTAG_TYPE9", 
    "AIM_MIXING", 
    "AIM_MIXING_TYPE0", 
    "AIM_MIXING_TYPE1", 
    "AIM_MIXING_TYPE2", 
    "AIM_MIXING_TYPE3", 
    "AIM_MIXING_TYPE4", 
    "AIM_MIXING_TYPE5", 
    "AIM_MIXING_TYPE6", 
    "AIM_NET", 
    "AIM_NET_TYPE0", 
    "AIM_NET_TYPE1", 
    "AIM_NET_TYPE2", 
    "AIM_NET_TYPE3", 
    "AIM_RELOADER", 
    "AIM_RELOADERTIMER", 
    "AIM_SPG_AIMENTRANCEMODE", 
    "AIM_SPG_AIMENTRANCEMODE_LAST", 
    "AIM_SPG_AIMENTRANCEMODE_STRATEGIC", 
    "AIM_SPG_AIMENTRANCEMODE_TRAJECTORY", 
    "AIM_SPG_AUTOCHANGEAIMMODE", 
    "AIM_SPG_AUTOCHANGEAIMMODE_TOOLTIP_BODY", 
    "AIM_SPG_AUTOCHANGEAIMMODE_TOOLTIP_HEADER", 
    "AIM_SPG_SCROLLSMOOTHINGENABLED", 
    "AIM_SPG_SHOTSRESULTINDICATOR", 
    "AIM_SPG_SHOTSRESULTINDICATOR_TOOLTIP_BODY", 
    "AIM_SPG_SHOTSRESULTINDICATOR_TOOLTIP_HEADER", 
    "AIM_SPG_SPGSCALEWIDGET", 
    "AIM_SPG_SPGSCALEWIDGET_TOOLTIP_BODY", 
    "AIM_SPG_SPGSCALEWIDGET_TOOLTIP_HEADER", 
    "AIM_SPG_SPGSTRATEGICCAMMODE", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_ALT", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_BASE", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_TOOLTIP_BODY", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_TOOLTIP_HEADER", 
    "AIM_X2", 
    "AIM_ZOOMINDICATOR", 
    "ALTERNATIVEVOICES_LABELS", 
    "ALTERNATIVEVOICES_LABELS_VOICEBATTLE", 
    "APPLY_BUTTON", 
    "AUTODETECTBUTTON", 
    "AUTODETECTBUTTON_DESCRIPTION", 
    "BATTLECOMM_ENABLECOMMENDATIONS", 
    "BATTLECOMM_SHOWCALLOUTMESSAGES", 
    "BATTLECOMM_SHOWCOMMINPLAYERLIST", 
    "BATTLECOMM_SHOWLOCATIONMARKERS", 
    "BATTLECOMM_SHOWMARKERS", 
    "BATTLECOMM_SHOWSTICKYMARKERS", 
    "BORDERLESSSIZE", 
    "BORDERLESSSIZE_DESCRIPTION", 
    "CANCEL_BUTTON", 
    "CHAT_CENSORSHIPMESSAGES", 
    "CHAT_CHATCONTACTSLISTONLY", 
    "CHAT_DISABLEBATTLECHAT", 
    "CHAT_ENABLESTORECHANNELSWINDOWS", 
    "CHAT_ENABLESTOREMANAGEMENTWINDOWS", 
    "CHAT_INVITESFROMFRIENDSONLY", 
    "CHAT_RECEIVECLANINVITESNOTIFICATIONS", 
    "CHAT_RECEIVEFRIENDSHIPREQUEST", 
    "CHAT_RECEIVEINVITESINBATTLE", 
    "CHAT_REMOVESPAM", 
    "CHAT_SHOWDATEMESSAGE", 
    "CHAT_SHOWJOINLEAVEMESSAGES", 
    "CHAT_SHOWTIMEMESSAGE", 
    "COLORCORRECTION", 
    "COLORCORRECTIONBTN_LABEL", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_BRIGHTNESS", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_CONTRAST", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_SATURATION", 
    "COLORSETTINGS_TAB_DEFAULT", 
    "COLORSETTINGS_TAB_FILTERS", 
    "COLORSETTINGS_TAB_FILTERS_INTENSITY", 
    "COLORSETTINGS_VIEW_AFTER", 
    "COLORSETTINGS_VIEW_BEFORE", 
    "COLORSETTINGS_VIEW_CLOSEBTN", 
    "COLORSETTINGS_VIEW_DESCRIPTION", 
    "COLORSETTINGS_VIEW_HEADER", 
    "COLORSETTINGS_VIEW_RESETBTN", 
    "COLORSETTINGS_VIEW_SUBTITLE", 
    "CURSORTITLE", 
    "CURSOR_ARCADETITLE", 
    "CURSOR_ARMORFLASHLIGHT", 
    "CURSOR_ARTYTITLE", 
    "CURSOR_CONTOURIMPENETRABLEZONE", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE0", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE1", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE2", 
    "CURSOR_CONTOURLABEL", 
    "CURSOR_CONTOURPENETRABLEZONE", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE0", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE1", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE2", 
    "CURSOR_CONTOURTITLE", 
    "CURSOR_CONTOUR_TYPE0", 
    "CURSOR_CONTOUR_TYPE0_TOOLTIP", 
    "CURSOR_CONTOUR_TYPE1", 
    "CURSOR_CONTOUR_TYPE1_TOOLTIP", 
    "CURSOR_OVERLAPCONTOUR", 
    "CURSOR_OVERLAPCONTOURLABEL", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_ATTENTION", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_BODY", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_HEADER", 
    "CURSOR_SERVERAIM", 
    "CURSOR_SNIPPERTITLE", 
    "CUSTOM_AA_MODE", 
    "CUSTOM_AA_MODE_DESCRIPTION", 
    "DEFAULTBTN", 
    "DEFAULTNAMEPREFIX", 
    "DRR_AUTOSCALER_ENABLED", 
    "DRR_AUTOSCALER_ENABLED_DESCRIPTION", 
    "DYNAMICCAMERA", 
    "DYNAMICFOV", 
    "DYNAMICFOV_DESCRIPTION", 
    "DYNAMICRENDERER", 
    "DYNAMICRENDERER_DESCRIPTION", 
    "EDGEDETECTAA", 
    "EFFECTS_QUALITY", 
    "EFFECTS_QUALITY_DESCRIPTION", 
    "FAR_PLANE", 
    "FAR_PLANE_DESCRIPTION", 
    "FEEDBACK", 
    "FEEDBACK_TAB_BATTLEBORDERMAP", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ALLSITUATIONALPERKS", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ASSISTSTUN", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BASECAPTURE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BASECAPTUREDROP", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BLOCKEDDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYBURNING", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYCRITICALHIT", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYDETECTION", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYDETECTIONDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYHPDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYKILL", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYRAMATTACK", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYTRACKDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_EVENTNAME", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_RECEIVEDCRITS", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_RECEIVEDDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_SHOWINBATTLE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_VEHICLEINFO", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_WORLDCOLLISION", 
    "FEEDBACK_TAB_BATTLEEVENTS_INFO", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_BATTLEEVENTS", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_CREWPERKS", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_INFORMATION", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_NEGATIVE", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_POSITIVE", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_VISIBLEEVENTS", 
    "FEEDBACK_TAB_BATTLEEVENTS_RECEIVEDDAMAGE", 
    "FEEDBACK_TAB_BORDERMAP_HIDEBORDERWARNING", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALT", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALWAYS", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALWAYSHIDE", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_HIDE", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_LABEL", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_DOTTED", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_HIDE", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_LABEL", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_WALL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_ALLYLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKDAMAGECOUNTTF", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKEDLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKEDVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_CRITLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_CRITVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGELABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGEMODULE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGEVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_ANIMATION", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_DAMAGE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_DYNAMICINDICATOR", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_TANKNAME", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_ALL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_SHOWALLIES", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_SHOWCRITS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_WITHOUTCRIT", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPELABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPE_EXTENDED", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPE_STANDARD", 
    "FEEDBACK_TAB_DAMAGELOGPANEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_ASSISTSTUN", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_BLOCKEDDAMAGE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DAMAGEASSIST", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DAMAGEDONE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILSLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_ALWAYS", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_BYALT", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_HIDE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONSLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONS_BOTTOM", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONS_TOPBOTTOM", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_BOTH", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_EVENTTYPESLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_NEGATIVE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_POSITIVE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE4", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE4", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SCREENALERT", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYASSIST", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYASSISTSTUN", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYBLOCK", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYDAMAGE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE4", 
    "FEEDBACK_TAB_DETAILSINFOBLOCK", 
    "FEEDBACK_TAB_EVENTSINFO", 
    "FEEDBACK_TAB_QUESTSPROGRESS", 
    "FEEDBACK_TAB_QUESTSPROGRESS_BATTLESCORELABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_CONDITIONSLABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_ENABLETIERGROUPING", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPBAR", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPDIFFERENCE", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPVALUES", 
    "FEEDBACK_TAB_QUESTSPROGRESS_STANDARDCONDITIONS_SHOWALL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_STANDARDCONDITIONS_SHOWPROGRESS", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPELABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_ALTERNATIVE", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_HIDDEN", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_STANDARD", 
    "FEEDBACK_TAB_RIBBONS_ARMORVALUE", 
    "FEEDBACK_TAB_RIBBONS_ASSISTSPOTVALUE", 
    "FEEDBACK_TAB_RIBBONS_ASSISTSTUN", 
    "FEEDBACK_TAB_RIBBONS_ASSISTTRACKVALUE", 
    "FEEDBACK_TAB_RIBBONS_BURNVALUE", 
    "FEEDBACK_TAB_RIBBONS_CAPTUREVALUE", 
    "FEEDBACK_TAB_RIBBONS_CRITVALUE", 
    "FEEDBACK_TAB_RIBBONS_DAMAGEVALUE", 
    "FEEDBACK_TAB_RIBBONS_DEFENCEVALUE", 
    "FEEDBACK_TAB_RIBBONS_RAMVALUE", 
    "FEEDBACK_TAB_RIBBONS_VISIBLEITEMSCOUNT", 
    "FLORA_QUALITY", 
    "FLORA_QUALITY_DESCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SETTINGS.getGraphicsSettingsOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SETTINGS"
}

**Additional Topics:** Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SETTINGS.sounds_acoustictype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SETTINGS"
}

**Additional Topics:** Sound and Audio, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SETTINGS.sounds_physicsquality_options

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SETTINGS"
}

**Additional Topics:** Sound and Audio, Resources and Configuration, Vehicle Physics and Movement, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SETTINGS.sounds_sounddevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SETTINGS"
}

**Additional Topics:** Sound and Audio, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SETTINGS_SECTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SPGAim

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 104, 
  "attribute_names": [
    "AIM_MAPPING", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_PASS", 
    "CONTACTS", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "GAME", 
    "GRAPHICS", 
    "Offset", 
    "QUESTS_PROGRESS", 
    "SCORE_PANEL", 
    "SECTIONS", 
    "SENIORITY_AWARDS", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "Section", 
    "_MAX_AUTO_RELOAD_HIGHLIGHTS_COUNT", 
    "_MAX_AUTO_SHOOT_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_ACCURACY_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_GUN_HIGHLIGHTS_COUNT", 
    "_MAX_ROCKET_ACCELERATION_HIGHLIGHTS_COUNT", 
    "_MAX_TURBOSHAFT_HIGHLIGHTS_COUNT", 
    "_MAX_TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "_ServerSettingsManager__checkUIHighlights", 
    "_buildAimSettings", 
    "_buildMarkersSettings", 
    "_buildSectionSettings", 
    "_extractValue", 
    "_hasKeyInSection", 
    "_mapValues", 
    "_setSettingsSections", 
    "_updateToVersion", 
    "applySettings", 
    "checkAutoReloadHighlights", 
    "checkAutoShootHighlights", 
    "checkDualAccuracyHighlights", 
    "checkDualGunHighlights", 
    "checkRocketAccelerationHighlights", 
    "checkTurboshaftHighlights", 
    "checkTwinGunHighlights", 
    "getAdvancedAchievementsEarningTimestamp", 
    "getAimSetting", 
    "getBPStorage", 
    "getBattleMattersQuestProgress", 
    "getBattleMattersQuestWasShowed", 
    "getDisableAnimTooltipFlag", 
    "getLastFullCompletedPM3OperationID", 
    "getLimitedUIProgress", 
    "getMarkersSetting", 
    "getNewYearStorage", 
    "getOnceOnlyHintsSetting", 
    "getOnceOnlyHintsSettings", 
    "getPM3InstalledVehDetails", 
    "getPM4InstalledVehDetails", 
    "getPersonalMission3Data", 
    "getPersonalMission4Data", 
    "getSection", 
    "getSectionSettings", 
    "getSections", 
    "getSessionStatsSettings", 
    "getSetting", 
    "getUIStorage", 
    "getUIStorage2", 
    "getVersion", 
    "getViewedReferralProgramSeason", 
    "isLimitedUICompleted", 
    "saveInBPStorage", 
    "saveInNewYearStorage", 
    "saveInUIStorage", 
    "saveInUIStorage2", 
    "setAdvancedAchievementsEarningTimestamp", 
    "setAimSettings", 
    "setBattleMattersQuestProgress", 
    "setBattleMattersQuestWasShowed", 
    "setDisableAnimTooltipFlag", 
    "setHintTutorialState", 
    "setLimitedUICompleted", 
    "setLimitedUIGroupProgress", 
    "setMarkersSettings", 
    "setOnceOnlyHintsSettings", 
    "setPM3VehDetailInstalled", 
    "setPM4OperationFirstEntrance", 
    "setPM4VehDetailInstalled", 
    "setPersonalMission3Data", 
    "setPersonalMission4Data", 
    "setQuestProgressSettings", 
    "setSectionSettings", 
    "setSections", 
    "setSessionStatsSettings", 
    "setSettings", 
    "setViewedReferralProgramSeason", 
    "settingsCache", 
    "updateBPStorageData", 
    "updateIsHintTutorial", 
    "updateUIStorageCounter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.BATTLE_BORDER_MAP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.BATTLE_COMM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.BATTLE_EVENTS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, Resources and Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.BATTLE_PASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.CONTACTS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.CONTROLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.DAMAGE_INDICATOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.DAMAGE_LOG

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.GAME

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.GRAPHICS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.Offset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Offset(offset, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.QUESTS_PROGRESS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.SCORE_PANEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.SENIORITY_AWARDS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.SESSION_STATS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.SITUATIONAL_PERKS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.SOUND

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.Section

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Section(masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._ServerSettingsManager__checkUIHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, maxVal, increase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._buildAimSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._buildMarkersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._buildSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._extractValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, storedValue, default, masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._hasKeyInSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._mapValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, storingValue, masks, offsets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._setSettingsSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager._updateToVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkAutoReloadHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkAutoShootHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkDualAccuracyHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkDualGunHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkRocketAccelerationHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, Vehicle Physics and Movement, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkTurboshaftHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkTwinGunHighlights

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getAimSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getBPStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getBattleMattersQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getBattleMattersQuestWasShowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getDisableAnimTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getLastFullCompletedPM3OperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getLimitedUIProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storageIdx, offset, ruleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getMarkersSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getNewYearStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getOnceOnlyHintsSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getOnceOnlyHintsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getPM3InstalledVehDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getPM4InstalledVehDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getPersonalMission3Data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getPersonalMission4Data

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSectionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSessionStatsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getUIStorage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getUIStorage2

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.getViewedReferralProgramSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.isLimitedUICompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.saveInBPStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.saveInNewYearStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.saveInUIStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.saveInUIStorage2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Progression and Economy, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setAimSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setBattleMattersQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lastSeenProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setBattleMattersQuestWasShowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives, Resources and Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setDisableAnimTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setHintTutorialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint, hintSeen, tutorialSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setLimitedUICompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setLimitedUIGroupProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setMarkersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Battle Interface and HUD, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setOnceOnlyHintsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPM3VehDetailInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPM4OperationFirstEntrance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPM4VehDetailInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPersonalMission3Data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPersonalMission4Data

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setQuestProgressSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setSectionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sections, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setSessionStatsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.setViewedReferralProgramSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.updateBPStorageData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.updateIsHintTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.ServerSettingsManager.updateUIStorageCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.ServerSettingsManager"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_SettingsCore__onAccountSettingsChanging", 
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
    "skeletons.account_helpers.settings_core.ISettingsCore"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore._SettingsCore__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.onOnceOnlyHintsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.onSettingsApplied

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.onSettingsReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.SettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.settings_core.SettingsCore.SettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore._getStunSwitch

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.g_playerEvents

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

**Additional Topics:** Events and Handlers, Resources and Configuration, XML and Game Configuration

### account_helpers.settings_core.SettingsCore.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- account_helpers.settings_core.SettingsCore - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- account_helpers.settings_core.SettingsCore.SPGAim - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getCredentials (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getRegionCode (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getServerSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.isAccountComplete (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getPeripheryName (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.setCredentials (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.update (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.setServerSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.setAccountComplete (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getBattlesCount (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.clear (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.getGuiCtx (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.ILobbyContext.collectUiStats (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.ILobbyContext - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.clearStorages (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.ISettingsCore.isReady (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.revertSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.applySetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.fini (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.applyStorages (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.ISettingsCore.interfaceScale (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.packSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.isSettingChanged (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.clear (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.ISettingsCore.serverSettings (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.init (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.previewSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.getSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.getApplyMethod (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.ISettingsCore.storages (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.ISettingsCore.options (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.applySettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ISettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ISettingsCore.confirmChanges (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkTurboshaftHighlights (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.BATTLE_EVENTS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.DAMAGE_INDICATOR (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setSessionStatsSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.GRAPHICS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.BATTLE_PASS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkDualGunHighlights (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.GAME (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getUIStorage (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setOnceOnlyHintsSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.updateBPStorageData (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getNewYearStorage (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._buildAimSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getBattleMattersQuestProgress (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPM4VehDetailInstalled (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._extractValue (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getPersonalMission4Data (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getPM3InstalledVehDetails (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.saveInNewYearStorage (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.isLimitedUICompleted (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkRocketAccelerationHighlights (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkDualAccuracyHighlights (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.Offset (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._setSettingsSections (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getPersonalMission3Data (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getDisableAnimTooltipFlag (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.SITUATIONAL_PERKS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getVersion (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getLastFullCompletedPM3OperationID (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPersonalMission4Data (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setMarkersSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setBattleMattersQuestWasShowed (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getAimSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getBPStorage (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setQuestProgressSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.DAMAGE_LOG (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._mapValues (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.SESSION_STATS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.SENIORITY_AWARDS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.applySettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.SOUND (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.saveInUIStorage (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSessionStatsSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._ServerSettingsManager__checkUIHighlights (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.Section (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getOnceOnlyHintsSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.saveInBPStorage (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.saveInUIStorage2 (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getViewedReferralProgramSeason (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._buildMarkersSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getLimitedUIProgress (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setSections (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkAutoReloadHighlights (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setLimitedUIGroupProgress (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getPM4InstalledVehDetails (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkAutoShootHighlights (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._buildSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setLimitedUICompleted (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setDisableAnimTooltipFlag (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.SCORE_PANEL (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setBattleMattersQuestProgress (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSections (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getMarkersSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setViewedReferralProgramSeason (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setAimSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setHintTutorialState (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getSection (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.updateUIStorageCounter (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getOnceOnlyHintsSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.BATTLE_COMM (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPM4OperationFirstEntrance (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.CONTACTS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPM3VehDetailInstalled (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getUIStorage2 (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.checkTwinGunHighlights (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.CONTROLS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.setPersonalMission3Data (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.BATTLE_BORDER_MAP (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.QUESTS_PROGRESS (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._hasKeyInSection (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager._updateToVersion (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.updateIsHintTutorial (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ServerSettingsManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.ServerSettingsManager.getBattleMattersQuestWasShowed (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.ArmorFlashlight - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.SETTINGS - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SETTINGS.sounds_sounddevice (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SETTINGS - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SETTINGS.getGraphicsSettingsOption (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SETTINGS - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SETTINGS.sounds_physicsquality_options (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SETTINGS - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SETTINGS.sounds_acoustictype (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.getIndex (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.onSettingsChanged (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.getScaleByIndex (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.get (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.onScaleExactlyChanged (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.onScaleChanged (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.fini (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.init (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.changeScale (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.getScaleOptions (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.InterfaceScaleManager - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.InterfaceScaleManager.scaleChanged (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.CONTOUR - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.settings_core.SettingsCore - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- account_helpers.settings_core.SettingsCore.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getNotifications (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getFilterDefault (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setManualData (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getNotificationDefault (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setUIFlag (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getFilterDefaults (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._getValue (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.completeVersionedRules (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setCounters (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getFavorites (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.clearCache (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getCounters (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setNotifications (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._readSection (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getNewbieHints (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setNewbieHints (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._readUserSection (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.isCleanPC (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getBattleHints (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getUIFlag (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getFilter (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getSessionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.rebindKey (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.convert (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setFavorites (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getSettingsDefault (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setBattleHints (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setFilter (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getManualData (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings._setValue (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.onSettingsChanging (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.clearVersionedRules (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.AccountSettings - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.AccountSettings.setSessionSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **INHERITS** -> skeletons.account_helpers.settings_core.ISettingsCore (Runtime class __bases__)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.clearStorages (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.onSettingsChanged (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.setOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore._SettingsCore__onAccountSettingsChanging (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.applySetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.isReady (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.fini (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.onSettingsApplied (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.applyStorages (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.onSettingsReady (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.SettingsCore.interfaceScale (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.packSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.isSettingChanged (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.unsetOverrideSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.clear (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.SettingsCore.serverSettings (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.init (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.previewSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.revertSettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.getSetting (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.getApplyMethod (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.onOnceOnlyHintsChanged (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.SettingsCore.storages (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_PROPERTY** -> account_helpers.settings_core.SettingsCore.SettingsCore.options (Runtime property descriptor)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.applySettings (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore.SettingsCore - **DECLARES_METHOD** -> account_helpers.settings_core.SettingsCore.SettingsCore.confirmChanges (Runtime class dictionary)
- account_helpers.settings_core.SettingsCore - **IMPORTS** -> Event (Runtime module namespace reference)