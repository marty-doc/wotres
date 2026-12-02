# gui.impl.lobby.stronghold_event.stronghold_event_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.impl.lobby.stronghold_event.stronghold_event_helpers
- **Objects:** 70
- **Updated:** 2026-12-02 11:13:17

## Objects

### gui.impl.lobby.stronghold_event.stronghold_event_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/stronghold_event/stronghold_event_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountSettings", 
    "Any", 
    "DEFAULT_EVENT_NAME", 
    "Optional", 
    "StrongholdEvent", 
    "TYPE_CHECKING", 
    "_logger", 
    "g_clanCache", 
    "getSettings", 
    "getStrongholdEventEnabled", 
    "getStrongholdEventName", 
    "isStrongholdEventBannerAvailable", 
    "logging", 
    "setSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.DEFAULT_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default_stronghold_event_name

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.StrongholdEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.g_clanCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.getStrongholdEventEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.getStrongholdEventName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (useDefault=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.isStrongholdEventBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.stronghold_event.stronghold_event_helpers.setSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

## Relationships

- gui.impl.lobby.stronghold_event.stronghold_event_helpers.StrongholdEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.stronghold_event.stronghold_event_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)