# gui.shared.account_settings_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.account_settings_helper
- **Objects:** 92
- **Updated:** 2026-12-02 11:16:23

## Objects

### gui.shared.account_settings_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/account_settings_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "AccountSettingsHelper", 
    "CONST_CONTAINER", 
    "GUI_START_BEHAVIOR", 
    "ISettingsCore", 
    "WelcomeScreen", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings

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

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.account_settings_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.shared.account_settings_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.shared.account_settings_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettingsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isWelcomeScreenShown", 
    "settingsCore", 
    "welcomeScreenShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettingsHelper.isWelcomeScreenShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, screen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettingsHelper"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.AccountSettingsHelper.welcomeScreenShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, screen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.AccountSettingsHelper"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.CONST_CONTAINER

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GUI_START_BEHAVIOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore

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

### gui.shared.account_settings_helper.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.account_settings_helper.WelcomeScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "CREW_NPS_WELCOME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.shared.account_settings_helper.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.account_settings_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.account_settings_helper.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.account_settings_helper.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.account_settings_helper.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.account_settings_helper.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.account_settings_helper.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER - **DECLARES_METHOD** -> gui.shared.account_settings_helper.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.account_settings_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.account_settings_helper.AccountSettingsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.account_settings_helper.AccountSettingsHelper - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettingsHelper.welcomeScreenShown (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettingsHelper - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettingsHelper.isWelcomeScreenShown (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.convert (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.account_settings_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.WelcomeScreen - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.account_settings_helper.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.account_settings_helper.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.account_settings_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.account_settings_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.init (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.account_settings_helper.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.account_settings_helper.ISettingsCore.options (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore - **DECLARES_METHOD** -> gui.shared.account_settings_helper.ISettingsCore.confirmChanges (Runtime class dictionary)