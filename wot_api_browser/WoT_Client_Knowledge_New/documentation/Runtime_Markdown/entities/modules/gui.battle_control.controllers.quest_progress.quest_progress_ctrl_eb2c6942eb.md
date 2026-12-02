# gui.battle_control.controllers.quest_progress.quest_progress_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.quest_progress.quest_progress_ctrl
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:13

## Objects

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/quest_progress/quest_progress_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "AccountSettings", 
    "BATTLE_CTRL_ID", 
    "BattleProgressStorage", 
    "BigWorld", 
    "DetailedProgressFormatter", 
    "Event", 
    "EventManager", 
    "IArenaPeriodController", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IEventsCache", 
    "ILobbyContext", 
    "LAST_SELECTED_PM_BRANCH", 
    "PM_STATE", 
    "QuestProgressController", 
    "R", 
    "RES_ICONS", 
    "_SCOPE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "createQuestProgressController", 
    "dependency", 
    "first", 
    "iteritems", 
    "itervalues", 
    "logging", 
    "personal_missions", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getCurrentScope", 
    "_getMetricsVisitors", 
    "_updateLocks", 
    "getBodyProgresses", 
    "getChangedConditions", 
    "getHeaderProgresses", 
    "getTimerConditions", 
    "getUniqueCompletionRequirement"
  ], 
  "bases": [
    "gui.server_events.personal_progress.storage.ClientProgressStorage"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage._getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage._getMetricsVisitors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage._updateLocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getBodyProgresses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getChangedConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getHeaderProgresses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getTimerConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getUniqueCompletionRequirement

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_makeBodyProgressData", 
    "hasProgressForReset"
  ], 
  "bases": [
    "gui.server_events.personal_progress.formatters.ProgressesFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter._makeBodyProgressData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter.hasProgressForReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidatePeriodInfo", 
    "setPeriodInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Vehicles, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.LAST_SELECTED_PM_BRANCH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastSelectedPMBranch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.PM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_STATE"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_QuestProgressController__clearCallback", 
    "_QuestProgressController__getFormatter", 
    "_QuestProgressController__setCallback", 
    "_QuestProgressController__updatePeriodInfo", 
    "_QuestProgressController__updateTimerConditions", 
    "areQuestsEnabledForArena", 
    "eventsCache", 
    "getControllerID", 
    "getCtrlScope", 
    "getInProgressQuests", 
    "getQuestFullData", 
    "getQuestHeaderProgresses", 
    "getQuestShortInfoData", 
    "getSelectedQuest", 
    "hasQuestsToPerform", 
    "invalidateArenaInfo", 
    "invalidatePeriodInfo", 
    "isInited", 
    "lobbyContext", 
    "selectQuest", 
    "sessionProvider", 
    "setPeriodInfo", 
    "showQuestProgressAnimation", 
    "startControl", 
    "stopControl", 
    "updateQuestProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__clearCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__setCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__updatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__updateTimerConditions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.areQuestsEnabledForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getInProgressQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getQuestFullData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCmpDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getQuestHeaderProgresses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCmpDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getQuestShortInfoData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.hasQuestsToPerform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.selectQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.showQuestProgressAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.updateQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, File System and Packages, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, File System and Packages, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, File System and Packages, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, File System and Packages, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, File System and Packages

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl._SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.createQuestProgressController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.quest_progress.quest_progress_ctrl.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager.hasAnyListener (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager.clear (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.EventManager.register (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.PM_STATE - **INHERITS** -> potapov_quests.PQ_STATE (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getResource (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl - **IMPORTS** -> personal_missions (Runtime module namespace reference)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl._SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.fini (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.start (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.stop (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.init (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.clear (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.update (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **INHERITS** -> gui.server_events.personal_progress.storage.ClientProgressStorage (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getHeaderProgresses (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getTimerConditions (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getBodyProgresses (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getChangedConditions (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage._getCurrentScope (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage._getMetricsVisitors (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage._updateLocks (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.BattleProgressStorage.getUniqueCompletionRequirement (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter - **INHERITS** -> gui.server_events.personal_progress.formatters.ProgressesFormatter (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter.hasProgressForReset (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.DetailedProgressFormatter._makeBodyProgressData (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.convert (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.isInited (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__updateTimerConditions (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.areQuestsEnabledForArena (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.showQuestProgressAnimation (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getInProgressQuests (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.invalidateArenaInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getQuestFullData (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__setCallback (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__clearCallback (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getQuestHeaderProgresses (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.updateQuestProgress (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__updatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.hasQuestsToPerform (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getQuestShortInfoData (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.selectQuest (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController._QuestProgressController__getFormatter (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.QuestProgressController.getSelectedQuest (Runtime class dictionary)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.quest_progress.quest_progress_ctrl.Event - **DECLARES_METHOD** -> gui.battle_control.controllers.quest_progress.quest_progress_ctrl.Event.clear (Runtime class dictionary)