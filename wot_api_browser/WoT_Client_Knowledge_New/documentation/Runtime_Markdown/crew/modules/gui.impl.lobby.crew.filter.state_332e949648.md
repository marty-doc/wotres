# gui.impl.lobby.crew.filter.state

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.filter.state
- **Objects:** 79
- **Updated:** 2026-12-02 11:11:29

## Objects

### gui.impl.lobby.crew.filter.state

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/filter/state.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "Event", 
    "FilterState", 
    "Iterable", 
    "Persistor", 
    "TANKMEN_LIST", 
    "ToggleGroupType", 
    "defaultdict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.state.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.filter.state.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.filter.state.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.state.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.crew.filter.state.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.filter.state.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.crew.filter.state.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.filter.state.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.filter.state.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.filter.state.FilterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUPS", 
    "_clear", 
    "_reinitState", 
    "clear", 
    "reinit", 
    "searchString", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.FilterState.GROUPS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.FilterState._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.FilterState._reinitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.FilterState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.FilterState.reinit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.FilterState.searchString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.FilterState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.FilterState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID, fieldID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.FilterState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.Persistor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Persistor__storableState", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.Persistor._Persistor__storableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.Persistor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.Persistor.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.Persistor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.Persistor.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.Persistor"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.TANKMEN_LIST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tankmenList

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.filter.state.ToggleGroupType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT", 
    "LOCATION", 
    "NATION", 
    "PERSONALDATATYPE", 
    "TANKMANKIND", 
    "TANKMANROLE", 
    "VEHICLECD", 
    "VEHICLEGRADE", 
    "VEHICLETIER", 
    "VEHICLETYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.ToggleGroupType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.ToggleGroupType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.filter.state.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.filter.state.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.filter.state.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.defaultdict - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.defaultdict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Persistor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.Persistor.load (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.Persistor._Persistor__storableState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Persistor - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.Persistor.save (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.ToggleGroupType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.ToggleGroupType - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.ToggleGroupType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.state.FilterState.searchString (Runtime property descriptor)
- gui.impl.lobby.crew.filter.state.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.FilterState._clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.FilterState._reinitState (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.FilterState.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.FilterState.reinit (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.FilterState.update (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.FilterState - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.filter.state.FilterState.state (Runtime property descriptor)
- gui.impl.lobby.crew.filter.state.FilterState - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.FilterState.GROUPS (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.filter.state.Event - **DECLARES_METHOD** -> gui.impl.lobby.crew.filter.state.Event.clear (Runtime class dictionary)
- gui.impl.lobby.crew.filter.state.Iterable - **INHERITS** -> __builtin__.object (Runtime class __bases__)