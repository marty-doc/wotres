# battle_royale.gui.game_control.progression_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.game_control.progression_controller
- **Objects:** 199
- **Updated:** 2026-12-02 10:57:37

## Objects

### battle_royale.gui.game_control.progression_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/game_control/progression_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountSettings", 
    "BRProgressionController", 
    "BRQuests", 
    "BR_PROGRESSION_POINTS_SEEN", 
    "BR_UI_SECTION", 
    "BaseProgressionWithBattleQuests", 
    "Event", 
    "IBRProgressionOnTokensController", 
    "IEventsCache", 
    "ILobbyContext", 
    "ProgressionOnConfig", 
    "ProgressionOnTokensController", 
    "_QuestInListContainer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getNonQuestBonuses", 
    "logging", 
    "lzip", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.progression_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.progression_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### battle_royale.gui.game_control.progression_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.game_control.progression_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.BRProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "PREV_POINTS_ACC_SETTINGS_KEY", 
    "PROGRESSION_QUEST_PREFIX", 
    "STORAGE_SECTION_ACC_SETTINGS_KEY", 
    "_getQuestContainer", 
    "progressionToken"
  ], 
  "bases": [
    "battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.BRProgressionController._getQuestContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.BRProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller.BRQuests

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "battle_royale.gui.game_control.progression_controller._QuestInListContainer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller.BR_PROGRESSION_POINTS_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

brProgressionPointsSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.BR_UI_SECTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleRoyale

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ProgressionFilterFuncKey", 
    "_BaseProgressionWithBattleQuests__getBattleQuestData", 
    "_getQuestContainer", 
    "getProgressionData", 
    "setSettings"
  ], 
  "bases": [
    "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests._BaseProgressionWithBattleQuests__getBattleQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests._getQuestContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.progression_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.progression_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.progression_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.progression_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.progression_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.progression_controller.ILobbyContext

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getMaxPoints", 
    "_getProgressionLevels", 
    "_getStages", 
    "fini", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "isEnabled", 
    "isFinished", 
    "setSettings"
  ], 
  "bases": [
    "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig._getMaxPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig._getProgressionLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig._getStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnConfig"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "PREV_POINTS_ACC_SETTINGS_KEY", 
    "STORAGE_SECTION_ACC_SETTINGS_KEY", 
    "_ProgressionOnTokensController__onTokensUpdate", 
    "_cachePoints", 
    "_getCachedPoints", 
    "_getProgressionLevels", 
    "eventsCache", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "init", 
    "lobbyContext", 
    "progressionToken", 
    "saveCurPoints"
  ], 
  "bases": [
    "battle_royale.skeletons.game_controller.IBRProgressionOnTokensController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController._ProgressionOnTokensController__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController._cachePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController._getCachedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController._getProgressionLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.game_control.progression_controller._QuestInListContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_filterFunc", 
    "eventsCache", 
    "getQuests", 
    "setQuestsIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller._QuestInListContainer._filterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller._QuestInListContainer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller._QuestInListContainer.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller._QuestInListContainer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller._QuestInListContainer.setQuestsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.progression_controller._QuestInListContainer"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### battle_royale.gui.game_control.progression_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.game_control.progression_controller.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.game_control.progression_controller.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- battle_royale.gui.game_control.progression_controller._QuestInListContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller._QuestInListContainer - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller._QuestInListContainer.setQuestsIds (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller._QuestInListContainer - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller._QuestInListContainer._filterFunc (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller._QuestInListContainer - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller._QuestInListContainer.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.game_control.progression_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.game_control.progression_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battle_royale.gui.game_control.progression_controller.BRProgressionController - **INHERITS** -> battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.BRProgressionController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.BRProgressionController._getQuestContainer (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **INHERITS** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.setSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.isFinished (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.isEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig._getStages (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.fini (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig._getMaxPoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig._getProgressionLevels (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.getProgressionData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnConfig - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **INHERITS** -> battle_royale.skeletons.game_controller.IBRProgressionOnTokensController (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController._ProgressionOnTokensController__onTokensUpdate (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController._getProgressionLevels (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController._cachePoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ProgressionOnTokensController._getCachedPoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.game_control.progression_controller.BRQuests - **INHERITS** -> battle_royale.gui.game_control.progression_controller._QuestInListContainer (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests - **INHERITS** -> battle_royale.gui.game_control.progression_controller.ProgressionOnConfig (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests._BaseProgressionWithBattleQuests__getBattleQuestData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests.setSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests.getProgressionData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.BaseProgressionWithBattleQuests._getQuestContainer (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getNotifications (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setManualData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._getValue (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setCounters (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getFavorites (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.clearCache (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getCounters (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setNotifications (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._readSection (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._readUserSection (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getFilter (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.rebindKey (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.convert (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setFavorites (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setFilter (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getManualData (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings._setValue (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller.AccountSettings - **DECLARES_METHOD** -> battle_royale.gui.game_control.progression_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- battle_royale.gui.game_control.progression_controller - **IMPORTS** -> Event (Runtime module namespace reference)