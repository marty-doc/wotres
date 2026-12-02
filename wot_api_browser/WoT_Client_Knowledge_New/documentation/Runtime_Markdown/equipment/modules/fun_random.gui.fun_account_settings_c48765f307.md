# fun_random.gui.fun_account_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.fun_account_settings
- **Objects:** 72
- **Updated:** 2026-12-02 10:59:27

## Objects

### fun_random.gui.fun_account_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/fun_account_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACCOUNT_SUBMODE_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "AccountSettingsConstants", 
    "FunAccountSettings", 
    "FunSubModeAccountSettings", 
    "KEY_SETTINGS", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "copy", 
    "setSubModeDefaultSettings"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings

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

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### fun_random.gui.fun_account_settings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### fun_random.gui.fun_account_settings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### fun_random.gui.fun_account_settings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.AccountSettingsConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM_ACCOUNT_SETTINGS", 
    "FUN_RANDOM_INFO_PAGE_SHOWN", 
    "FUN_RANDOM_SEEN_TRIGGERS_COMPLETION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunAccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getSettings", 
    "_setSettings", 
    "getIsTriggerCompletionSeen", 
    "setIsTriggerCompletionSeen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunAccountSettings._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.FunAccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunAccountSettings._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.FunAccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunAccountSettings.getIsTriggerCompletionSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, triggerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.FunAccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunAccountSettings.setIsTriggerCompletionSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, triggerID, isSeen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.FunAccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getSettings", 
    "isInfoPageShown", 
    "setInfoPageShown", 
    "setSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.FunSubModeAccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings.isInfoPageShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.FunSubModeAccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings.setInfoPageShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.FunSubModeAccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.fun_account_settings.FunSubModeAccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.KEY_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.fun_account_settings.setSubModeDefaultSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- fun_random.gui.fun_account_settings.FunAccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_account_settings.FunAccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.FunAccountSettings.getIsTriggerCompletionSeen (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunAccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.FunAccountSettings.setIsTriggerCompletionSeen (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunAccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.FunAccountSettings._getSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunAccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.FunAccountSettings._setSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.FunSubModeAccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.FunSubModeAccountSettings.isInfoPageShown (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.FunSubModeAccountSettings.setInfoPageShown (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.FunSubModeAccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings - **DECLARES_METHOD** -> fun_random.gui.fun_account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettingsConstants - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.fun_account_settings - **IMPORTS** -> copy (Runtime module namespace reference)