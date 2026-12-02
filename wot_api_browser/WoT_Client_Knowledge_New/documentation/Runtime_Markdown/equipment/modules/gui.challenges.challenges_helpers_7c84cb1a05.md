# gui.challenges.challenges_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.challenges.challenges_helpers
- **Objects:** 65
- **Updated:** 2026-12-02 11:04:45

## Objects

### gui.challenges.challenges_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/challenges/challenges_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountSettings", 
    "ChallengesMissions", 
    "GUI_SETTINGS", 
    "TIME_BEFORE_END_OF_EXPIRATION", 
    "absolute_import", 
    "getChallengesInfoUrl", 
    "getSettings", 
    "setSettings", 
    "setVisitedChallenge", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface

### gui.challenges.challenges_helpers.AccountSettings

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

### gui.challenges.challenges_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.challenges.challenges_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.challenges.challenges_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.challenges.challenges_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.challenges.challenges_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.challenges.challenges_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.ChallengesMissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHALLENGES_BUNDLE_ANIMATION_SHOWN", 
    "CHALLENGES_BUNDLE_SHOWN", 
    "CHALLENGES_INFO_SHOWN", 
    "SETTINGS", 
    "VISITED_CHALLENGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.challenges.challenges_helpers.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.TIME_BEFORE_END_OF_EXPIRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86460

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.challenges.challenges_helpers.getChallengesInfoUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.challenges.challenges_helpers.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.setSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.challenges.challenges_helpers.setVisitedChallenge

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (challengeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.challenges.challenges_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.challenges.challenges_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.challenges.challenges_helpers.ChallengesMissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.challenges.challenges_helpers.AccountSettings - **DECLARES_METHOD** -> gui.challenges.challenges_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)