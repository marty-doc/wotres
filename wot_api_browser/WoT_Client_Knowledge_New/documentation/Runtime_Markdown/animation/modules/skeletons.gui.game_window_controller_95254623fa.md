# skeletons.gui.game_window_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui.game_window_controller
- **Objects:** 118
- **Updated:** 2026-12-02 11:22:46

## Objects

### skeletons.gui.game_window_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/game_window_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GameWindowController", 
    "IEventsCache", 
    "IGameWindowController", 
    "ILobbyContext", 
    "URLMacros", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_addListeners", 
    "_onSyncCompleted", 
    "_openWindow", 
    "_removeListeners", 
    "_showWindow", 
    "eventsCache", 
    "fini", 
    "getUrl", 
    "hideWindow", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameWindowController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.GameWindowController._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController._openWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.GameWindowController._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController.getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController.hideWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.GameWindowController.showWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.GameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IEventsCache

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Entities and Components, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Statistics and Analytics, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.IEventsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IGameWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getUrl", 
    "getUrl", 
    "hideWindow", 
    "showWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IGameWindowController._getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IGameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IGameWindowController.getUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IGameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IGameWindowController.hideWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IGameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.IGameWindowController.showWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.IGameWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.ILobbyContext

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Entities and Components

### skeletons.gui.game_window_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Clans and Team Play, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Client-Server Communication, Entities and Components

### skeletons.gui.game_window_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### skeletons.gui.game_window_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.ILobbyContext"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### skeletons.gui.game_window_controller.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.game_window_controller.URLMacros"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Equipment and Consumables

### skeletons.gui.game_window_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

## Relationships

- skeletons.gui.game_window_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_PROPERTY** -> skeletons.gui.game_window_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getGroups (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_PROPERTY** -> skeletons.gui.game_window_controller.IEventsCache.prefetcher (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.fini (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_PROPERTY** -> skeletons.gui.game_window_controller.IEventsCache.questsProgress (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getCompensation (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_PROPERTY** -> skeletons.gui.game_window_controller.IEventsCache.isStarted (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.start (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_PROPERTY** -> skeletons.gui.game_window_controller.IEventsCache.waitForSync (Runtime property descriptor)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.stop (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.init (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.clear (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getRentAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getEvents (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getActions (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.update (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getItemAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- skeletons.gui.game_window_controller.IEventsCache - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- skeletons.gui.game_window_controller.IGameWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- skeletons.gui.game_window_controller.IGameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IGameWindowController.getUrl (Runtime class dictionary)
- skeletons.gui.game_window_controller.IGameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IGameWindowController.showWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.IGameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IGameWindowController.hideWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.IGameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.IGameWindowController._getUrl (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_PROPERTY** -> skeletons.gui.game_window_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.update (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.clear (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_PROPERTY** -> skeletons.gui.game_window_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- skeletons.gui.game_window_controller.ILobbyContext - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **INHERITS** -> skeletons.gui.game_control.IGameWindowController (Runtime class __bases__)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController.getUrl (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController._showWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController._onSyncCompleted (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController._removeListeners (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController.fini (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController._addListeners (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController.onDisconnected (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController.showWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController.onLobbyInited (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController._openWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController.onAvatarBecomePlayer (Runtime class dictionary)
- skeletons.gui.game_window_controller.GameWindowController - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.GameWindowController.hideWindow (Runtime class dictionary)
- skeletons.gui.game_window_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- skeletons.gui.game_window_controller.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.game_window_controller.URLMacros - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.URLMacros.parse (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.URLMacros.clear (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.URLMacros._getUserMacrosName (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.URLMacros.hasMarcos (Runtime class dictionary)
- skeletons.gui.game_window_controller.URLMacros - **DECLARES_METHOD** -> skeletons.gui.game_window_controller.URLMacros._replace (Runtime class dictionary)