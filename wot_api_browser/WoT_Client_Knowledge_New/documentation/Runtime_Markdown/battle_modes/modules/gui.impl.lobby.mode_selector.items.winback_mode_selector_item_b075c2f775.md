# gui.impl.lobby.mode_selector.items.winback_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.items.winback_mode_selector_item
- **Objects:** 78
- **Updated:** 2026-12-02 11:12:41

## Objects

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/items/winback_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AccountSettings", 
    "ModeSelectorPopoverEvent", 
    "PREBATTLE_ACTION_NAME", 
    "R", 
    "RandomModeSelectorItem", 
    "Winback", 
    "WinbackModeSelectorItem", 
    "battle_selector_items", 
    "g_eventBus", 
    "getWinbackSetting", 
    "replaceNoneKwargsModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings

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

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.ModeSelectorPopoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onInitializing", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.Winback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_WinbackModeSelectorItem__fillCardModel", 
    "_WinbackModeSelectorItem__onAccountSettingsChanging", 
    "_WinbackModeSelectorItem__onModeSelectorPopoverEvent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isInfoIconVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "getViewModel", 
    "isSelected", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__fillCardModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__onAccountSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__onModeSelectorPopoverEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.getWinbackSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.winback_mode_selector_item.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.ModeSelectorPopoverEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.RandomModeSelectorItem._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.Winback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.random_mode_selector_item.RandomModeSelectorItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__fillCardModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem.isSelected (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.winback_mode_selector_item.WinbackModeSelectorItem._WinbackModeSelectorItem__onModeSelectorPopoverEvent (Runtime class dictionary)