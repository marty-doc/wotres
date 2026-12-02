# gui.server_events.personal_missions_navigation

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.personal_missions_navigation
- **Objects:** 123
- **Updated:** 2026-12-02 11:16:18

## Objects

### gui.server_events.personal_missions_navigation

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/personal_missions_navigation.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "EventSystemEntity", 
    "IEventsCache", 
    "ILobbyContext", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PersonalMissionsNavigation", 
    "SOUNDS", 
    "WWISE", 
    "_PMNavigationInfo", 
    "dependency", 
    "methodcaller"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.EventSystemEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_navigation.EventSystemEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.server_events.personal_missions_navigation.EventSystemEntity.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_navigation.EventSystemEntity.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_navigation.EventSystemEntity.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.server_events.personal_missions_navigation.EventSystemEntity.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.EventSystemEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_navigation.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_navigation.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_navigation.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.personal_missions_navigation.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.PM_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PersonalMissionsNavigation__navigationInfo", 
    "_PersonalMissionsNavigation__onProgressUpdated", 
    "_PersonalMissionsNavigation__setWWISEGlobal", 
    "_dispose", 
    "_eventsCache", 
    "_lobbyCtx", 
    "_onSettingsChanged", 
    "_populate", 
    "getBranch", 
    "getChain", 
    "getChainID", 
    "getOperation", 
    "getOperationID", 
    "setBranch", 
    "setChainID", 
    "setOperationID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._PersonalMissionsNavigation__onProgressUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._PersonalMissionsNavigation__setWWISEGlobal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getOperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setOperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.personal_missions_navigation.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AMBIENT", 
    "AWARD_LIST_AWARD_WINDOW", 
    "AWARD_WINDOW", 
    "BRANCH_DEFAULT", 
    "BRANCH_SELECTED", 
    "CHAIN_NAV_CLICK", 
    "COMMON_SOUND_SPACE", 
    "FIRST_RUN_AWARD_APPEARANCE", 
    "FOUR_AWARD_LISTS_RECEIVED", 
    "FREE_AWARD_LIST_SPENT", 
    "MAX_MISSIONS_ZOOM", 
    "MIN_MISSIONS_ZOOM", 
    "MUSIC", 
    "ONE_AWARD_LIST_RECEIVED", 
    "ONE_AWARD_LIST_RECEIVED_CONFIRM", 
    "OPERATION_NAV_CLICK", 
    "OPERATION_NAV_CLICK_ANIMATION", 
    "REGION_CLICK", 
    "RTCP_DEBRIS_CONTROL", 
    "RTCP_MISSIONS_NUMBER", 
    "RTCP_MISSIONS_ZOOM", 
    "RTCP_MISSION_BRANCH", 
    "RTCP_OVERLAY", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_MISSIONS", 
    "TANK_AWARD_WINDOW", 
    "WOMAN_AWARD_WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation._PMNavigationInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_DEFAULT_OPERATIONS", 
    "getBranchID", 
    "getChainID", 
    "getOperationID", 
    "setBranchID", 
    "setChainID", 
    "setOperationID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation._PMNavigationInfo.getBranchID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation._PMNavigationInfo.getChainID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation._PMNavigationInfo.getOperationID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation._PMNavigationInfo.setBranchID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation._PMNavigationInfo.setChainID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.personal_missions_navigation._PMNavigationInfo.setOperationID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.personal_missions_navigation._PMNavigationInfo"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_missions_navigation.methodcaller

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

methodcaller(name, ...) --> methodcaller object

Return a callable object that calls the given method on its operand.
After f = methodcaller('name'), the call f(r) returns r.name().
After g = methodcaller('name', 'date', foo=1), the call g(r) returns
r.name('date', foo=1).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- gui.server_events.personal_missions_navigation.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getOperation (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._onSettingsChanged (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getChain (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._populate (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._dispose (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setBranch (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getChainID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._PersonalMissionsNavigation__setWWISEGlobal (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation._PersonalMissionsNavigation__onProgressUpdated (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setChainID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.getBranch (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation.setOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.server_events.personal_missions_navigation - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.personal_missions_navigation.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_navigation.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_navigation.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_navigation.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_navigation.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_navigation.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_navigation.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.start (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.personal_missions_navigation.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.init (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.update (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.IEventsCache - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.server_events.personal_missions_navigation.EventSystemEntity - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.EventSystemEntity.addListener (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.server_events.personal_missions_navigation.EventSystemEntity - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_missions_navigation._PMNavigationInfo - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation._PMNavigationInfo.setBranchID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation._PMNavigationInfo.setChainID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation._PMNavigationInfo.getBranchID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation._PMNavigationInfo.getChainID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation._PMNavigationInfo.setOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation._PMNavigationInfo - **DECLARES_METHOD** -> gui.server_events.personal_missions_navigation._PMNavigationInfo.getOperationID (Runtime class dictionary)
- gui.server_events.personal_missions_navigation - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.server_events.personal_missions_navigation.methodcaller - **INHERITS** -> __builtin__.object (Runtime class __bases__)