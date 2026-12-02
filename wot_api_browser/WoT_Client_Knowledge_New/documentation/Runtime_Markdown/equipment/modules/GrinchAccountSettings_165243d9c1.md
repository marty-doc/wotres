# GrinchAccountSettings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchAccountSettings
- **Objects:** 64
- **Updated:** 2026-12-02 10:56:51

## Objects

### GrinchAccountSettings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchAccountSettings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "BANNER_SEEN", 
    "_GRINCH_KEY", 
    "absolute_import", 
    "getSettings", 
    "isBannerSeen", 
    "setBannerSeen", 
    "setSettings"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings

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

### GrinchAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### GrinchAccountSettings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.BANNER_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

bannerSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings._GRINCH_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch_key

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.getSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.isBannerSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.setBannerSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seen=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### GrinchAccountSettings.setSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

## Relationships

- GrinchAccountSettings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setManualData (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._getValue (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setCounters (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.clearCache (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getCounters (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._readSection (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getFilter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.convert (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setFilter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getManualData (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings._setValue (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchAccountSettings.AccountSettings.setSessionSettings (Runtime class dictionary)