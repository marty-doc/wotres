# gui.marathon.marathon_event

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.marathon.marathon_event
- **Objects:** 306
- **Updated:** 2026-12-02 11:14:37

## Objects

### gui.marathon.marathon_event

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/marathon/marathon_event.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ItemPackEntry", 
    "MARATHON_REWARD_WAS_SHOWN_PREFIX", 
    "MARATHON_VIDEO_WAS_SHOWN_PREFIX", 
    "MarathonConfig", 
    "MarathonEvent", 
    "MarathonEventContainer", 
    "MarathonResourceManager", 
    "MarathonState", 
    "MarathonWarning", 
    "ONE_DAY", 
    "VIEW_ALIAS", 
    "VehiclesBonus", 
    "ZERO_TIME", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "getVehicleCrewReward", 
    "logging", 
    "mergeBonuses", 
    "natsorted", 
    "partial", 
    "prbEntityProperty", 
    "showBrowserOverlayView", 
    "showMarathonReward", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.AccountSettings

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

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, User Interface

### gui.marathon.marathon_event.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Events and Handlers, User Interface

### gui.marathon.marathon_event.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### gui.marathon.marathon_event.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### gui.marathon.marathon_event.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### gui.marathon.marathon_event.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### gui.marathon.marathon_event.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input, Resources and Configuration

### gui.marathon.marathon_event.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Social Features and Communication

### gui.marathon.marathon_event.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.marathon.marathon_event.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, Vehicles

### gui.marathon.marathon_event.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.marathon.marathon_event.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.marathon.marathon_event.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.marathon.marathon_event.IItemsCache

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

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.marathon.marathon_event.ILobbyContext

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

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.marathon.marathon_event.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.marathon.marathon_event.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.ItemPackEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ItemPackEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ItemPackEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.compensation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.extra

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.iconSource

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.title

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.ItemPackEntry.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MARATHON_REWARD_WAS_SHOWN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

marathonRewardScreenWasShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MARATHON_VIDEO_WAS_SHOWN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

marathonRewardVideoWasShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EMPTY_PATH", 
    "FINISH_SALE_TIME", 
    "REWARD_STYLE_URL_IGB", 
    "REWARD_VEHICLE_URL", 
    "REWARD_VEHICLE_URL_IGB", 
    "URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_MarathonEvent__getHangarFlagHeaderIcon", 
    "_MarathonEvent__getHangarFlagStateIcon", 
    "_MarathonEvent__getProgress", 
    "_MarathonEvent__getRewardShownMarkKey", 
    "_MarathonEvent__getTooltip", 
    "_MarathonEvent__marathonFilterFunc", 
    "_MarathonEvent__rewardQuestsFilterFunc", 
    "_MarathonEvent__setScreenWasShown", 
    "_MarathonEvent__styleQuestFilterFunc", 
    "_eventsCache", 
    "_getQuestsWithRewards", 
    "_getRemainingRewards", 
    "_getUrl", 
    "_itemsCache", 
    "_lobbyContext", 
    "_packRewards", 
    "backBtnLabel", 
    "checkForWarnings", 
    "getClosestStatusUpdateTime", 
    "getExtraTimeToBuy", 
    "getFinishSaleTime", 
    "getHangarFlag", 
    "getMarathonDiscount", 
    "getMarathonFlagState", 
    "getMarathonPostProgress", 
    "getMarathonPostProgressionDiscount", 
    "getMarathonProgress", 
    "getMarathonQuests", 
    "getMarathonStyleUrlIgb", 
    "getMarathonVehicleUrl", 
    "getMarathonVehicleUrlIgb", 
    "getPreviewBuyBtnData", 
    "getQuestsData", 
    "getRewardsForQuestNumber", 
    "getState", 
    "getStyleQuestReward", 
    "getTokensData", 
    "getTooltipHeader", 
    "getUrl", 
    "getVehicleCrewReward", 
    "getVehiclePreviewTitleTooltip", 
    "hasIgbLink", 
    "icons", 
    "isAvailable", 
    "isEnabled", 
    "isPostRewardObtained", 
    "isRewardObtained", 
    "label", 
    "prbEntity", 
    "prefix", 
    "remainingPackedRewards", 
    "remainingRewards", 
    "rewardPostfix", 
    "setState", 
    "showFlagTooltipBottom", 
    "showRewardScreen", 
    "showRewardVideo", 
    "styleID", 
    "tabTooltip", 
    "tooltips", 
    "updateQuestsData", 
    "vehicle", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getHangarFlagStateIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getRewardShownMarkKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__marathonFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, q)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__setScreenWasShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__styleQuestFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, q)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.MarathonEvent._getQuestsWithRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent._getRemainingRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent._getUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent._packRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.backBtnLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.checkForWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.marathon.marathon_event.MarathonEvent.getClosestStatusUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getExtraTimeToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event.MarathonEvent.getFinishSaleTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event.MarathonEvent.getMarathonDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getMarathonFlagState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getMarathonPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getMarathonPostProgressionDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.getMarathonProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getMarathonQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.MarathonEvent.getMarathonStyleUrlIgb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getMarathonVehicleUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.MarathonEvent.getMarathonVehicleUrlIgb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.MarathonEvent.getPreviewBuyBtnData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.marathon.marathon_event.MarathonEvent.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.MarathonEvent.getRewardsForQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getStyleQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.MarathonEvent.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.getVehicleCrewReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.getVehiclePreviewTitleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Vehicles

### gui.marathon.marathon_event.MarathonEvent.hasIgbLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.icons

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.isPostRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.isRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.prefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.remainingPackedRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.remainingRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.rewardPostfix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.showFlagTooltipBottom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.showRewardScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.showRewardVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEvent.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.tabTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.tooltips

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEvent.updateQuestsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.MarathonEvent.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.MarathonEvent.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEventContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "_override", 
    "getGroupStartFinishTime", 
    "getGroupTimeInterval", 
    "getQuestStartFinishTime", 
    "getQuestTimeInterval", 
    "getTimeFromGroupStart", 
    "setGroup", 
    "setPostRewardObtained", 
    "setQuest", 
    "setRewardObtained", 
    "setState", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEventContainer._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEventContainer._override

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEventContainer.getGroupStartFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEventContainer.getGroupTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEventContainer.getQuestStartFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.MarathonEventContainer.getQuestTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.MarathonEventContainer.getTimeFromGroupStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEventContainer.setGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonEventContainer.setPostRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEventContainer.setQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests, currentStep)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event.MarathonEventContainer.setRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.MarathonEventContainer.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonResourceManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_getDateTimeText", 
    "_getIcons", 
    "_getIconsResource", 
    "_getLabelObject", 
    "_getResouce", 
    "_getTitleMakeTooltip", 
    "_getTooltipString", 
    "_getTooltips", 
    "_getVehiclePreviewBodyString", 
    "_initialize", 
    "getBuyBtnDisabledData", 
    "getBuyBtnDiscountData", 
    "getBuyBtnEnabledData", 
    "getEmptyTooltip", 
    "getExtraTimeToBuy", 
    "getHangarFlag", 
    "getHangarFlagTooltip", 
    "getTitleNotStartedTooltip", 
    "getTitleTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getDateTimeText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getIconsResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getLabelObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getResouce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getTitleMakeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipBody, addInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getTooltipString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._getVehiclePreviewBodyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnDisabledData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnDiscountData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discount, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnEnabledData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getExtraTimeToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getHangarFlagTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getTitleNotStartedTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonResourceManager.getTitleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, finishSaleTime, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event.MarathonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "DISABLED_STATE", 
    "ENABLED_STATE", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED", 
    "UNKNOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.MarathonWarning

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "NONE", 
    "WRONG_BATTLE_TYPE", 
    "WRONG_VEH_TYPE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.marathon.marathon_event.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.marathon.marathon_event.VehiclesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus._VehiclesBonus__getVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleInfo, iconGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.checkIsCompensatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.compensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getRentBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getRentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getRentDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getRentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getRentWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getTmanRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.getVehiclesCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.isNonZeroCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.isRentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.VehiclesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event.ZERO_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event._logger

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

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.marathon.marathon_event.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.marathon.marathon_event.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.marathon.marathon_event.getVehicleCrewReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehiclesReward)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.natsorted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seq)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_event.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.marathon.marathon_event.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.marathon.marathon_event.showMarathonReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD, videoShownKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

## Relationships

- gui.marathon.marathon_event.MarathonEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonStyleUrlIgb (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.isRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getClosestStatusUpdateTime (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.prefix (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.rewardPostfix (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.tabTooltip (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getVehiclePreviewTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.backBtnLabel (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.showRewardVideo (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.isEnabled (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getRewardShownMarkKey (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.vehicle (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.updateQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.hasIgbLink (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._packRewards (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getState (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._getQuestsWithRewards (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getVehicleCrewReward (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.styleID (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getPreviewBuyBtnData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.showRewardScreen (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.isPostRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonProgress (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__setScreenWasShown (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getStyleQuestReward (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.remainingRewards (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonVehicleUrlIgb (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.checkForWarnings (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._getRemainingRewards (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getHangarFlagStateIcon (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getTooltipHeader (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.showFlagTooltipBottom (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonDiscount (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.tooltips (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.vehicleID (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getTokensData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__marathonFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._getUrl (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonPostProgressionDiscount (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.prbEntity (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.setState (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.remainingPackedRewards (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getProgress (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.label (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getUrl (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonQuests (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonFlagState (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonPostProgress (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getRewardsForQuestNumber (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.MarathonEvent.icons (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.isAvailable (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getMarathonVehicleUrl (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent._MarathonEvent__styleQuestFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEvent.getFinishSaleTime (Runtime class dictionary)
- gui.marathon.marathon_event.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.marathon.marathon_event.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonWarning - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_event - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.marathon.marathon_event.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.format (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.compensation (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus - **DECLARES_METHOD** -> gui.marathon.marathon_event.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.marathon.marathon_event.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonEventContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.getGroupStartFinishTime (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.setGroup (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer._initialize (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.setRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.getTimeFromGroupStart (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer._override (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.setPostRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.getQuestTimeInterval (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.getQuestStartFinishTime (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.getGroupTimeInterval (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.setQuest (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonEventContainer.setState (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getTooltips (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getLabelObject (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getTitleMakeTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getIconsResource (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnDiscountData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getVehiclePreviewBodyString (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getDateTimeText (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getHangarFlagTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getIcons (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getEmptyTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._initialize (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnDisabledData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getTooltipString (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnEnabledData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager.getTitleNotStartedTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event.MarathonResourceManager._getResouce (Runtime class dictionary)
- gui.marathon.marathon_event - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.marathon.marathon_event - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.marathon.marathon_event.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getGroups (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.IEventsCache.prefetcher (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.fini (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.IEventsCache.questsProgress (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getCompensation (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.IEventsCache.isStarted (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.start (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.IEventsCache.waitForSync (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.stop (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.init (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.clear (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getRentAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getEvents (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getActions (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.update (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getItemAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.marathon.marathon_event.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.marathon.marathon_event.IItemsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.IItemsCache.waitForSync (Runtime property descriptor)
- gui.marathon.marathon_event.IItemsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.IItemsCache.items (Runtime property descriptor)
- gui.marathon.marathon_event.IItemsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.marathon.marathon_event.IItemsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IItemsCache.update (Runtime class dictionary)
- gui.marathon.marathon_event.IItemsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IItemsCache.fini (Runtime class dictionary)
- gui.marathon.marathon_event.IItemsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IItemsCache.init (Runtime class dictionary)
- gui.marathon.marathon_event.IItemsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_event - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.marathon.marathon_event.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.description (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.extra (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_METHOD** -> gui.marathon.marathon_event.ItemPackEntry._make (Runtime class dictionary)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_METHOD** -> gui.marathon.marathon_event.ItemPackEntry._replace (Runtime class dictionary)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_METHOD** -> gui.marathon.marathon_event.ItemPackEntry._asdict (Runtime class dictionary)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.id (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.count (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.title (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.compensation (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.type (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ItemPackEntry.groupID (Runtime property descriptor)
- gui.marathon.marathon_event - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.marathon.marathon_event.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getNotifications (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setManualData (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._getValue (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setCounters (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getFavorites (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.clearCache (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getCounters (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setNotifications (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._readSection (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._readUserSection (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getFilter (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.rebindKey (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.convert (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setFavorites (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setFilter (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getManualData (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings._setValue (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings - **DECLARES_METHOD** -> gui.marathon.marathon_event.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.update (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.clear (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_PROPERTY** -> gui.marathon.marathon_event.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.marathon.marathon_event.ILobbyContext - **DECLARES_METHOD** -> gui.marathon.marathon_event.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)