# gui.shared.utils.requesters.quest_deltas_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.quest_deltas_settings
- **Objects:** 65
- **Updated:** 2026-12-02 11:17:32

## Objects

### gui.shared.utils.requesters.quest_deltas_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/quest_deltas_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountSettings", 
    "IterableUserDict", 
    "PY3", 
    "QUESTS", 
    "QUEST_DELTAS", 
    "QuestDeltasSettings", 
    "absolute_import", 
    "iteritems", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.quest_deltas_settings.IterableUserDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "UserDict.UserDict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.QUESTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

quests

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.QUEST_DELTAS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

questDeltas

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.QuestDeltasSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_saveToSettings"
  ], 
  "bases": [
    "UserDict.IterableUserDict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.QuestDeltasSettings._saveToSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.quest_deltas_settings.QuestDeltasSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.quest_deltas_settings.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

## Relationships

- gui.shared.utils.requesters.quest_deltas_settings.IterableUserDict - **INHERITS** -> UserDict.UserDict (Runtime class __bases__)
- gui.shared.utils.requesters.quest_deltas_settings - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.convert (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.utils.requesters.quest_deltas_settings.QuestDeltasSettings - **INHERITS** -> UserDict.IterableUserDict (Runtime class __bases__)
- gui.shared.utils.requesters.quest_deltas_settings.QuestDeltasSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.quest_deltas_settings.QuestDeltasSettings._saveToSettings (Runtime class dictionary)