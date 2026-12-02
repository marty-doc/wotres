# gui.ranked_battles.ranked_helpers.year_position_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.ranked_battles.ranked_helpers.year_position_provider
- **Objects:** 117
- **Updated:** 2026-12-02 11:15:57

## Objects

### gui.ranked_battles.ranked_helpers.year_position_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ranked_battles/ranked_helpers/year_position_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "IItemsCache", 
    "IWebController", 
    "ONE_MINUTE", 
    "RANKED_YEAR_POSITION", 
    "RankedYearPositionCtx", 
    "RankedYearPositionProvider", 
    "YEAR_STRIPE_CLIENT_TOKEN", 
    "YEAR_STRIPE_SERVER_TOKEN", 
    "_POSITION_SYNC_TIME", 
    "_WEB_AVAILABLE_SYNC_TIME", 
    "_logger", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "isPlayerAccount", 
    "logging"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Controls and Input

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RANKED_YEAR_POSITION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rankedYearPosition

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Security and Validation

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_RankedYearPositionProvider__getInvokeDelay", 
    "_RankedYearPositionProvider__hasServerFinalToken", 
    "_RankedYearPositionProvider__invoke", 
    "_RankedYearPositionProvider__itemsCache", 
    "_RankedYearPositionProvider__webController", 
    "_setFakePosition", 
    "isStarted", 
    "start", 
    "stop", 
    "yearPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__getInvokeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__hasServerFinalToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._setFakePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.yearPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.YEAR_STRIPE_CLIENT_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ranked_final_ready

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider.YEAR_STRIPE_SERVER_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ranked_2021_final_top

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider._POSITION_SYNC_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider._WEB_AVAILABLE_SYNC_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.year_position_provider._logger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.ranked_battles.ranked_helpers.year_position_provider.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.ranked_battles.ranked_helpers.year_position_provider.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.yearPosition (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._setFakePosition (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__invoke (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.stop (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__hasServerFinalToken (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.isStarted (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider.start (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionProvider._RankedYearPositionProvider__getInvokeDelay (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.getRequestType (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isClanSyncRequired (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.RankedYearPositionCtx.isCaching (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers.year_position_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.items (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.update (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.fini (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.init (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.invalidate (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.addListener (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getAccountProfile (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.requestUsers (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanCommonData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.stop (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanDbID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isLoggedOn (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.fini (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.sendRequest (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.login (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.removeListener (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getLimits (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isAvailable (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getClanDossier (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.resyncLogin (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getWebRequester (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isStarted (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.start (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.init (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.changeState (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getStateID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.onStateUpdated (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.isEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNotifications (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setManualData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._getValue (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setCounters (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFavorites (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getCounters (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setNotifications (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._readSection (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._readUserSection (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getFilter (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.rebindKey (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.convert (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setFavorites (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setFilter (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getManualData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings._setValue (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.year_position_provider.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.year_position_provider - **IMPORTS** -> constants (Runtime module namespace reference)