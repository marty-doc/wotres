# gui.prb_control.entities.ranked.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.ranked.pre_queue.entity
- **Objects:** 242
- **Updated:** 2026-12-02 11:15:32

## Objects

### gui.prb_control.entities.ranked.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/ranked/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "GUI_START_BEHAVIOR", 
    "IRankedBattlesController", 
    "ISettingsCore", 
    "PREBATTLE_ACTION_NAME", 
    "PeriodicEntryPoint", 
    "PreQueueEntity", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "R", 
    "RankedActionsValidator", 
    "RankedEntity", 
    "RankedEntryPoint", 
    "RankedPermissions", 
    "RankedQueueCtx", 
    "RankedScheduler", 
    "RankedVehiclesWatcher", 
    "SelectResult", 
    "SoftException", 
    "_logger", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "logging", 
    "prequeue_storage_getter", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, BigWorld Engine, Entities and Components

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, BigWorld Engine, Entities and Components

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.GUI_START_BEHAVIOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GUI_START_BEHAVIOR

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, BigWorld Engine

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Crew and Skills

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Battle Logic, BigWorld Engine

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Crew and Skills

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, BigWorld Engine

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Client-Server Communication

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RES_ROOT", 
    "_controller", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.ranked.pre_queue.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.R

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

**Additional Topics:** XML and Game Configuration, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_RankedEntity__processWelcome", 
    "_RankedEntity__rankedController", 
    "_RankedEntity__settingsCore", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "invalidate", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._RankedEntity__processWelcome

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RES_ROOT", 
    "_controller"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.entity.PeriodicEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedEntryPoint._RES_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedEntryPoint"
}

**Additional Topics:** XML and Game Configuration, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RankedScheduler__rankedController", 
    "_getController", 
    "_getResRoot"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler._getResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_RankedVehiclesWatcher__itemsCache", 
    "_RankedVehiclesWatcher__lobbyContext", 
    "_RankedVehiclesWatcher__onServerSettingsChanged", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._RankedVehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.ranked.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity._logger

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.ranked.pre_queue.entity.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.ranked.pre_queue.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.ranked.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._RankedVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntryPoint - **INHERITS** -> gui.periodic_battles.prb_control.entity.PeriodicEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntryPoint._RES_ROOT (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._RankedEntity__processWelcome (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.ranked.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.ranked.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler - **INHERITS** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler._getResRoot (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.RankedScheduler._getController (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.isReady (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applySetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.packSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.clear (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.getSetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.storages (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_PROPERTY** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.options (Runtime property descriptor)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.applySettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNotifications (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setManualData (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._getValue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setCounters (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFavorites (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearCache (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getCounters (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setNotifications (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._readSection (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._readUserSection (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getFilter (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.rebindKey (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.convert (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setFavorites (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setFilter (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getManualData (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings._setValue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.ranked.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.ranked.pre_queue.entity.PeriodicEntryPoint.select (Runtime class dictionary)