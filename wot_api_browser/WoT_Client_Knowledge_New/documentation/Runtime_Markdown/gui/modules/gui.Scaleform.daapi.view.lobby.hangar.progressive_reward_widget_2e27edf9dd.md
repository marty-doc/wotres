# gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget
- **Objects:** 174
- **Updated:** 2026-12-02 11:01:31

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/progressive_reward_widget.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IS_LOOT_BOXES_ENABLED", 
    "PROGRESSIVE_REWARD_VISITED", 
    "ProgressiveRewardWidget", 
    "ProgressiveRewardWidgetMeta", 
    "R", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "getProgressiveRewardVO", 
    "logging", 
    "showProgressiveRewardWindow", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IS_LOOT_BOXES_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isLootBoxesEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.PROGRESSIVE_REWARD_VISITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

progressiveRewardVisited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ProgressiveRewardWidget__onItemsCacheSyncCompleted", 
    "_ProgressiveRewardWidget__onServerSettingsChange", 
    "_ProgressiveRewardWidget__onSyncCompleted", 
    "_ProgressiveRewardWidget__update", 
    "_dispose", 
    "_eventsCache", 
    "_itemsCache", 
    "_lobbyContext", 
    "_populate", 
    "onWidgetClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProgressiveRewardWidgetMeta.ProgressiveRewardWidgetMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._ProgressiveRewardWidget__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._ProgressiveRewardWidget__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._ProgressiveRewardWidget__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._ProgressiveRewardWidget__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget.onWidgetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "onWidgetClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta.onWidgetClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.R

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

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget._logger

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

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.getProgressiveRewardVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.showProgressiveRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidgetMeta.onWidgetClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProgressiveRewardWidgetMeta.ProgressiveRewardWidgetMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._ProgressiveRewardWidget__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._ProgressiveRewardWidget__onSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._ProgressiveRewardWidget__onServerSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget.onWidgetClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ProgressiveRewardWidget._ProgressiveRewardWidget__onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.progressive_reward_widget.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)