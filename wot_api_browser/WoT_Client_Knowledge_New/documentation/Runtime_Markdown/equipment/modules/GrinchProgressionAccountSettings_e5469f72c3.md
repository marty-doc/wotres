# GrinchProgressionAccountSettings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchProgressionAccountSettings
- **Objects:** 66
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchProgressionAccountSettings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/GrinchProgressionAccountSettings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "CLAIMABLE_REWARDS_SEEN_COUNT", 
    "IS_FIRST_ENTRY", 
    "POINTS_SEEN_COUNT", 
    "PREVIOUS_POINTS_COUNT", 
    "PREVIOUS_TOTAL_POINTS_COUNT", 
    "_GRINCH_PROGRESSION_KEY", 
    "absolute_import", 
    "getSettings", 
    "setSettings"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings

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

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Progression and Economy

### GrinchProgressionAccountSettings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Progression and Economy

### GrinchProgressionAccountSettings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### GrinchProgressionAccountSettings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Battle Logic, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Battle Logic, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### GrinchProgressionAccountSettings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Progression and Economy, Resources and Configuration, Security and Validation

### GrinchProgressionAccountSettings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Controls and Input, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Battle Logic, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Battle Logic, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Vehicles

### GrinchProgressionAccountSettings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.CLAIMABLE_REWARDS_SEEN_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

claimable_rewards_seen_count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.IS_FIRST_ENTRY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

is_first_entry

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.POINTS_SEEN_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

points_seen_count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.PREVIOUS_POINTS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

previous_points_count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.PREVIOUS_TOTAL_POINTS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

previous_total_points_count

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings._GRINCH_PROGRESSION_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression_key

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.getSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### GrinchProgressionAccountSettings.setSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

## Relationships

- GrinchProgressionAccountSettings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setManualData (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._getValue (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setCounters (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.clearCache (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getCounters (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._readSection (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getFilter (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.convert (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setFilter (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getManualData (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings._setValue (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings - **DECLARES_METHOD** -> GrinchProgressionAccountSettings.AccountSettings.setSessionSettings (Runtime class dictionary)