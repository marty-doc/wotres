# GrinchProgressionPersonality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchProgressionPersonality
- **Objects:** 67
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchProgressionPersonality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/GrinchProgressionPersonality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "BATTLE_PROGRESS_CATEGORY", 
    "KEY_SETTINGS", 
    "absolute_import", 
    "addBattleProgressCategory", 
    "extendAccountSettings", 
    "fini", 
    "init", 
    "initProgression", 
    "preInit", 
    "start"
  ]
}

**Additional Topics:** Progression and Economy

### GrinchProgressionPersonality.AccountSettings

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

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Progression and Economy

### GrinchProgressionPersonality.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Progression and Economy

### GrinchProgressionPersonality.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### GrinchProgressionPersonality.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Battle Logic, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Battle Logic, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### GrinchProgressionPersonality.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Progression and Economy, Resources and Configuration, Security and Validation

### GrinchProgressionPersonality.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Controls and Input, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Battle Logic, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Battle Logic, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### GrinchProgressionPersonality.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.BATTLE_PROGRESS_CATEGORY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "WR_RANDOM_QUESTS", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Progression and Economy

### GrinchProgressionPersonality.KEY_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.addBattleProgressCategory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extBattleProgressCategory, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Progression and Economy

### GrinchProgressionPersonality.extendAccountSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionPersonality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### GrinchProgressionPersonality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### GrinchProgressionPersonality.initProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### GrinchProgressionPersonality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### GrinchProgressionPersonality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

## Relationships

- GrinchProgressionPersonality.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setManualData (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._getValue (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setCounters (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.clearCache (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getCounters (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._readSection (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getFilter (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.convert (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setFilter (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getManualData (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings._setValue (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.onSettingsChanging (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionPersonality.AccountSettings.setSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- GrinchProgressionPersonality.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)