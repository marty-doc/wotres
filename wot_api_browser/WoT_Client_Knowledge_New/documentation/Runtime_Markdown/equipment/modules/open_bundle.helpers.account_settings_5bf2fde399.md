# open_bundle.helpers.account_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.helpers.account_settings
- **Objects:** 76
- **Updated:** 2026-12-02 11:22:21

## Objects

### open_bundle.helpers.account_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/helpers/account_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "OPEN_BUNDLE_ENTRY_POINT_SHOWN", 
    "OPEN_BUNDLE_INTRO_SHOWN", 
    "OPEN_BUNDLE_NOTIFICATIONS", 
    "OPEN_BUNDLE_REMINDER_SHOWN", 
    "OPEN_BUNDLE_START_SHOWN", 
    "absolute_import", 
    "getEntryPointSettings", 
    "getIntroSettings", 
    "getNotificationSettings", 
    "isEntryPointShown", 
    "isIntroShown", 
    "isNotificationShown", 
    "isReminderNotificationShown", 
    "isStartNotificationShown", 
    "setEntryPointShown", 
    "setIntroShown", 
    "setIsNotificationShown", 
    "setReminderNotificationShown", 
    "setStartNotificationShown"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings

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

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Store and Purchases

### open_bundle.helpers.account_settings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Store and Purchases

### open_bundle.helpers.account_settings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### open_bundle.helpers.account_settings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### open_bundle.helpers.account_settings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, Store and Purchases

### open_bundle.helpers.account_settings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### open_bundle.helpers.account_settings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.helpers.account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.OPEN_BUNDLE_ENTRY_POINT_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundleEntryIntroShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.OPEN_BUNDLE_INTRO_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundleIntroShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.OPEN_BUNDLE_NOTIFICATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.OPEN_BUNDLE_REMINDER_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundleEndSoonShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.OPEN_BUNDLE_START_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundleStartShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.getEntryPointSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.getIntroSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.getNotificationSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.isEntryPointShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.isIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.isNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sectionName, bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.isReminderNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.isStartNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.setEntryPointShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.setIntroShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.setIsNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sectionName, bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.setReminderNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

### open_bundle.helpers.account_settings.setStartNotificationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bundleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Store and Purchases, XML and Game Configuration

## Relationships

- open_bundle.helpers.account_settings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setManualData (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._getValue (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setCounters (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.clearCache (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getCounters (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._readSection (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getFilter (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setSettings (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.convert (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getSettings (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setFilter (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getManualData (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings._setValue (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- open_bundle.helpers.account_settings.AccountSettings - **DECLARES_METHOD** -> open_bundle.helpers.account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)