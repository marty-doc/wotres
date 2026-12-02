# account_helpers.counter_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/account_helpers.counter_settings
- **Objects:** 138
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.counter_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/counter_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "IAnonymizerController", 
    "ICommendationsController", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IVehiclePostProgressionController", 
    "NEW_SETTINGS_COUNTER", 
    "_NEW_SETTING_COUNTER_VISIBILITY_VALIDATORS", 
    "_countNewSettingsItems", 
    "_filterSettings", 
    "_getSettingsFromStorage", 
    "_getTabData", 
    "_packCounter", 
    "_setSettingsToStorage", 
    "_tryGrouping", 
    "absolute_import", 
    "dependency", 
    "dropCounters", 
    "getCountNewSettings", 
    "getNewSettings", 
    "invalidateSettings", 
    "isNewSettingCounterVisible", 
    "settings_constants", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.counter_settings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### account_helpers.counter_settings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### account_helpers.counter_settings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### account_helpers.counter_settings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Security and Validation, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### account_helpers.counter_settings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.IAnonymizerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.IAnonymizerController.isAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.IAnonymizerController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.IAnonymizerController.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### account_helpers.counter_settings.IAnonymizerController.isRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.IAnonymizerController.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ICommendationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ICommendationsController.isCommendationsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ICommendationsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ICommendationsController.isLiveTagsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ICommendationsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### account_helpers.counter_settings.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### account_helpers.counter_settings.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Resources and Configuration

### account_helpers.counter_settings.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### account_helpers.counter_settings.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### account_helpers.counter_settings.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Resources and Configuration

### account_helpers.counter_settings.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### account_helpers.counter_settings.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Resources and Configuration

### account_helpers.counter_settings.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.IVehiclePostProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### account_helpers.counter_settings.IVehiclePostProgressionController.getInvalidProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, existingIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### account_helpers.counter_settings.IVehiclePostProgressionController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### account_helpers.counter_settings.IVehiclePostProgressionController.isDisabledFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### account_helpers.counter_settings.IVehiclePostProgressionController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### account_helpers.counter_settings.IVehiclePostProgressionController.isExistsFor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### account_helpers.counter_settings.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### account_helpers.counter_settings.IVehiclePostProgressionController.processVehExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### account_helpers.counter_settings.NEW_SETTINGS_COUNTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newSettingsCounter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings._countNewSettingsItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dictItem, count)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings._filterSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings._getSettingsFromStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings._getTabData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatedData, searchTabID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings._packCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabData, state, subTabID, controlID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings._setSettingsToStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings._tryGrouping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controlID, grouping)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.dropCounters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.getCountNewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.getNewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.invalidateSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName, subTabName, controlIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Security and Validation, XML and Game Configuration

### account_helpers.counter_settings.isNewSettingCounterVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### account_helpers.counter_settings.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- account_helpers.counter_settings.IVehiclePostProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.counter_settings.IVehiclePostProgressionController - **DECLARES_METHOD** -> account_helpers.counter_settings.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController - **DECLARES_METHOD** -> account_helpers.counter_settings.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController - **DECLARES_METHOD** -> account_helpers.counter_settings.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController - **DECLARES_METHOD** -> account_helpers.counter_settings.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController - **DECLARES_METHOD** -> account_helpers.counter_settings.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController - **DECLARES_METHOD** -> account_helpers.counter_settings.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController - **DECLARES_METHOD** -> account_helpers.counter_settings.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- account_helpers.counter_settings - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- account_helpers.counter_settings.ICommendationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.counter_settings.ICommendationsController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- account_helpers.counter_settings.ICommendationsController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.counter_settings.IAnonymizerController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.IAnonymizerController.isAnonymized (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.IAnonymizerController.isRestricted (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.IAnonymizerController.isEnabled (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.IAnonymizerController.isInBattle (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController - **DECLARES_METHOD** -> account_helpers.counter_settings.IAnonymizerController.setAnonymized (Runtime class dictionary)
- account_helpers.counter_settings - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.counter_settings.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ILimitedUIController.isInited (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_METHOD** -> account_helpers.counter_settings.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_METHOD** -> account_helpers.counter_settings.ILimitedUIController.stopObserves (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_METHOD** -> account_helpers.counter_settings.ILimitedUIController.completeRule (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_METHOD** -> account_helpers.counter_settings.ILimitedUIController.completeAllRules (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_METHOD** -> account_helpers.counter_settings.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ILimitedUIController.isEnabled (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_METHOD** -> account_helpers.counter_settings.ILimitedUIController.startObserves (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ILimitedUIController.version (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_METHOD** -> account_helpers.counter_settings.ILimitedUIController.stopObserve (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ILimitedUIController.configVersion (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_METHOD** -> account_helpers.counter_settings.ILimitedUIController.startObserve (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- account_helpers.counter_settings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getNotifications (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setManualData (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._getValue (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setCounters (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getFavorites (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.clearCache (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getCounters (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setNotifications (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._readSection (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._readUserSection (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getFilter (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.rebindKey (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.convert (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setFavorites (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setFilter (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getManualData (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings._setValue (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings - **DECLARES_METHOD** -> account_helpers.counter_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getCredentials (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getRegionCode (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getServerSettings (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.isAccountComplete (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getPeripheryName (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.setCredentials (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.update (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.setServerSettings (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.setAccountComplete (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getBattlesCount (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.clear (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.getGuiCtx (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_PROPERTY** -> account_helpers.counter_settings.ILobbyContext.collectUiStats (Runtime property descriptor)
- account_helpers.counter_settings.ILobbyContext - **DECLARES_METHOD** -> account_helpers.counter_settings.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)