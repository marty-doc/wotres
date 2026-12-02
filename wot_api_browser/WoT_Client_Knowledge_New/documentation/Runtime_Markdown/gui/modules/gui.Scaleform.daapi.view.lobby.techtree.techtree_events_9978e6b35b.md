# gui.Scaleform.daapi.view.lobby.techtree.techtree_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.techtree.techtree_events
- **Objects:** 191
- **Updated:** 2026-12-02 11:02:16

## Objects

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AccountSettings", 
    "Event", 
    "EventManager", 
    "IEventsCache", 
    "IItemsCache", 
    "ISystemMessages", 
    "ITechTreeEventsListener", 
    "ONE_DAY", 
    "SCH_CLIENT_MSG_TYPE", 
    "TECH_TREE_ACTION_POSTFIX", 
    "TOP_OF_TREE_CONFIG", 
    "TechTreeEventsListener", 
    "_GROUP_NAME_SEPARATOR", 
    "_NOTIFY_THRESHOLD", 
    "_SettingsCache", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getActionInfoData", 
    "lfilter", 
    "lmap", 
    "nations", 
    "operator"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.Event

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.Event"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "actions", 
    "fini", 
    "getActiveAction", 
    "getFinishTime", 
    "getNations", 
    "getTimeTillEnd", 
    "getUserName", 
    "getVehicles", 
    "hasActiveAction", 
    "init", 
    "onEventsUpdated", 
    "onSettingsChanged", 
    "setNationViewed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.actions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getNations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.hasActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.setNationViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TECH_TREE_ACTION_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_techtree

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TOP_OF_TREE_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

topOfTree

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_TechTreeEventsListener__actionNotifierCondition", 
    "_TechTreeEventsListener__eventFilter", 
    "_TechTreeEventsListener__eventsCache", 
    "_TechTreeEventsListener__getActions", 
    "_TechTreeEventsListener__getActualEventID", 
    "_TechTreeEventsListener__getNations", 
    "_TechTreeEventsListener__getUserName", 
    "_TechTreeEventsListener__getVehicleCDsWereInBattle", 
    "_TechTreeEventsListener__getVehicles", 
    "_TechTreeEventsListener__itemsCache", 
    "_TechTreeEventsListener__notifyAboutExpiration", 
    "_TechTreeEventsListener__onAccountShowGUI", 
    "_TechTreeEventsListener__onInventoryUpdated", 
    "_TechTreeEventsListener__systemMessages", 
    "_TechTreeEventsListener__update", 
    "actions", 
    "fini", 
    "getActiveAction", 
    "getFinishTime", 
    "getNations", 
    "getTimeTillEnd", 
    "getUserName", 
    "getVehicles", 
    "hasActiveAction", 
    "init", 
    "setNationViewed"
  ], 
  "bases": [
    "skeletons.gui.techtree_events.ITechTreeEventsListener"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__actionNotifierCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__eventFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getActualEventID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getVehicleCDsWereInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__notifyAboutExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__onInventoryUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.actions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getNations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.hasActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.setNationViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._GROUP_NAME_SEPARATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

!

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._NOTIFY_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

432000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_NATIONS", 
    "_NOTIFIED", 
    "_defaultValue", 
    "_getSettings", 
    "_setSettings", 
    "isNotified", 
    "selectNation", 
    "setNotified", 
    "update", 
    "viewedNations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache._defaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.isNotified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.selectNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.setNotified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.viewedNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.g_playerEvents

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.getActionInfoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_events.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache._defaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache._getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.setNotified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.isNotified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.selectNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache.viewedNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events._SettingsCache._setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **INHERITS** -> skeletons.gui.techtree_events.ITechTreeEventsListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__notifyAboutExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.setNationViewed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.actions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__eventFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__actionNotifierCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getActiveAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener.getNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getActualEventID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__getVehicleCDsWereInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.TechTreeEventsListener._TechTreeEventsListener__onInventoryUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.proto (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getActiveAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.setNationViewed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.actions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.ITechTreeEventsListener.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.EventManager.register (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_events.Event - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.techtree_events.Event.clear (Runtime class dictionary)